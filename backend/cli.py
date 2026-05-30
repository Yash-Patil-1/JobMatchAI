"""
CLI tool to test the ML pipeline end-to-end.
Usage:
    python cli.py parse <resume_file>
    python cli.py match <resume_file> <job_description_text>
    python cli.py scrape <search_term> [location]
    python cli.py graph <skill_name>
"""

import sys
import json
import argparse
from pathlib import Path

from services.parser import parse_resume_file
from services.nlp_pipeline import NLPPipeline
from services.embedding import EmbeddingService
from services.matcher import MatcherService
from services.graph_service import GraphService
from services.job_scraper import JobScraperService


def cmd_parse(args):
    """Parse a resume file and display extracted info."""
    filepath = Path(args.file)
    if not filepath.exists():
        print(f"❌ File not found: {filepath}")
        return

    print(f"📄 Parsing: {filepath.name}")
    print("-" * 50)

    # Read file
    file_bytes = filepath.read_bytes()
    raw_text = parse_resume_file(file_bytes, filepath.name)

    print(f"📝 Extracted {len(raw_text)} characters of text")
    print()

    # NLP extraction
    nlp = NLPPipeline()
    parsed = nlp.parse_resume(raw_text)

    print(f"👤 Name: {parsed['name'] or 'Not detected'}")
    print(f"📧 Email: {parsed['email'] or 'Not detected'}")
    print(f"📱 Phone: {parsed['phone'] or 'Not detected'}")
    print()
    print(f"🛠️  Skills ({len(parsed['skills'])}):")
    for skill in parsed['skills']:
        print(f"   • {skill}")
    print()
    print(f"💼 Experience ({len(parsed['experience'])} entries):")
    for exp in parsed['experience']:
        print(f"   • {exp['title']}")
    print()
    print(f"🎓 Education ({len(parsed['education'])} entries):")
    for edu in parsed['education']:
        print(f"   • {edu['degree']}")
    print()
    print(f"📜 Certifications: {parsed['certifications'] or 'None detected'}")


def cmd_match(args):
    """Match a resume against a job description."""
    filepath = Path(args.file)
    if not filepath.exists():
        print(f"❌ File not found: {filepath}")
        return

    job_desc = args.job_description

    print(f"📄 Resume: {filepath.name}")
    print(f"💼 Job: {job_desc[:80]}...")
    print("-" * 50)
    print("⏳ Loading models...")

    # Parse resume
    file_bytes = filepath.read_bytes()
    raw_text = parse_resume_file(file_bytes, filepath.name)

    # Initialize services
    nlp = NLPPipeline()
    embedding_service = EmbeddingService()
    graph_service = GraphService()
    matcher = MatcherService(embedding_service, graph_service)

    # Extract info
    parsed = nlp.parse_resume(raw_text)
    job_skills, _ = nlp.extract_job_skills(job_desc)

    # Generate embeddings
    resume_embedding = embedding_service.encode(raw_text)
    job_embedding = embedding_service.encode(job_desc)

    # Compute match
    result = matcher.compute_match(
        resume_skills=parsed['skills'],
        resume_text=raw_text,
        resume_embedding=resume_embedding,
        job_skills=job_skills,
        job_text=job_desc,
        job_embedding=job_embedding,
        resume_experience=parsed['experience'],
        resume_education=parsed['education'],
    )

    print()
    print(f"🎯 Overall Match Score: {result['overall_score'] * 100:.1f}%")
    print()
    print("📊 Breakdown:")
    print(f"   Skills:     {result['breakdown']['skills_score'] * 100:.1f}%")
    print(f"   Experience: {result['breakdown']['experience_score'] * 100:.1f}%")
    print(f"   Education:  {result['breakdown']['education_score'] * 100:.1f}%")
    print(f"   Graph Bonus:{result['breakdown']['graph_bonus'] * 100:.1f}%")
    print()
    print(f"✅ Matched Skills: {', '.join(result['matched_skills']) or 'None'}")
    print(f"❌ Missing Skills: {', '.join(result['missing_skills']) or 'None'}")
    print(f"⭐ Bonus Skills:   {', '.join(result['bonus_skills']) or 'None'}")
    print()
    print(f"💬 Explanation: {result['explanation']}")


def cmd_scrape(args):
    """Scrape live job postings."""
    print(f"🔍 Searching: '{args.search_term}' in '{args.location or 'anywhere'}'")
    print("-" * 50)

    scraper = JobScraperService()
    jobs = scraper.scrape(
        search_term=args.search_term,
        location=args.location or "",
        results_wanted=args.count,
        site_name=["indeed", "linkedin"],
    )

    if not jobs:
        print("❌ No jobs found. Try different keywords.")
        return

    print(f"✅ Found {len(jobs)} jobs:\n")
    for i, job in enumerate(jobs, 1):
        print(f"  {i}. {job['title']}")
        print(f"     🏢 {job['company'] or 'Unknown'} | 📍 {job['location'] or 'Remote'}")
        print(f"     🔗 {job['url'][:60]}..." if job.get('url') else "")
        print()


def cmd_graph(args):
    """Query the skills knowledge graph."""
    graph_service = GraphService()
    info = graph_service.get_skill_info(args.skill)

    if not info:
        print(f"❌ Skill '{args.skill}' not found in graph.")
        print("   Try: Python, JavaScript, Machine Learning, Docker, etc.")
        return

    print(f"🕸️  Skill: {info['name']}")
    print(f"   Category: {info['category']}")
    print(f"   Connections: {info['connections']}")
    print(f"   Related skills:")
    for skill in info['related']:
        print(f"     • {skill}")


def main():
    parser = argparse.ArgumentParser(description="JobMatchAI CLI — Test the ML pipeline")
    subparsers = parser.add_subparsers(dest="command")

    # Parse command
    parse_parser = subparsers.add_parser("parse", help="Parse a resume file")
    parse_parser.add_argument("file", help="Path to resume (PDF or DOCX)")

    # Match command
    match_parser = subparsers.add_parser("match", help="Match resume against job description")
    match_parser.add_argument("file", help="Path to resume (PDF or DOCX)")
    match_parser.add_argument("job_description", help="Job description text")

    # Scrape command
    scrape_parser = subparsers.add_parser("scrape", help="Scrape live job postings")
    scrape_parser.add_argument("search_term", help="Job title to search")
    scrape_parser.add_argument("location", nargs="?", default="", help="Location (optional)")
    scrape_parser.add_argument("--count", type=int, default=10, help="Number of results")

    # Graph command
    graph_parser = subparsers.add_parser("graph", help="Query skills knowledge graph")
    graph_parser.add_argument("skill", help="Skill name to look up")

    args = parser.parse_args()

    if args.command == "parse":
        cmd_parse(args)
    elif args.command == "match":
        cmd_match(args)
    elif args.command == "scrape":
        cmd_scrape(args)
    elif args.command == "graph":
        cmd_graph(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
