export default function SkillTag({ skill, type = 'matched', delay = 0 }) {
  const styles = {
    matched: 'skill-matched',
    missing: 'skill-missing',
    bonus: 'skill-bonus',
    neutral: 'skill-neutral',
  }

  return (
    <span
      className={`stagger-item ${styles[type] || styles.neutral}`}
      style={{ animationDelay: `${delay}ms` }}
    >
      {skill}
    </span>
  )
}
