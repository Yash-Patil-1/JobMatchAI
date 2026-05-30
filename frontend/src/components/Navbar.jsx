import { Link, useLocation } from 'react-router-dom'
import { Github } from 'lucide-react'

const navItems = [
  { path: '/', label: 'Dashboard' },
  { path: '/match', label: 'Match' },
  { path: '/jobs', label: 'Jobs' },
  { path: '/skills-graph', label: 'Graph' },
]

export default function Navbar() {
  const location = useLocation()

  return (
    <nav className="fixed top-0 left-0 right-0 z-50 border-b border-rail bg-void/90 backdrop-blur-sm">
      <div className="max-w-content mx-auto px-6">
        <div className="flex items-center justify-between h-14">
          {/* Logo */}
          <Link to="/" className="flex items-center gap-2">
            <span className="text-heading-sm font-semibold text-frost tracking-tight">
              JobMatch<span className="text-brand-blue">AI</span>
            </span>
          </Link>

          {/* Nav Links */}
          <div className="hidden md:flex items-center gap-6">
            {navItems.map((item) => (
              <Link
                key={item.path}
                to={item.path}
                className={
                  location.pathname === item.path
                    ? 'nav-link-active'
                    : 'nav-link'
                }
              >
                {item.label}
              </Link>
            ))}
          </div>

          {/* Right */}
          <a
            href="https://github.com/Yash-Patil-1"
            target="_blank"
            rel="noopener noreferrer"
            className="text-ash hover:text-frost transition-colors"
            aria-label="GitHub"
          >
            <Github className="w-5 h-5" />
          </a>
        </div>
      </div>
    </nav>
  )
}
