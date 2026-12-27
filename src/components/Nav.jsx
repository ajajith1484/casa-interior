import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { AnimatePresence, motion } from 'motion/react';
import { site } from '../data/site.js';

const EASE = [0.22, 1, 0.36, 1];

export default function Nav({ className = '' }) {
  const [open, setOpen] = useState(false);
  const [full, setFull] = useState(1280);
  const nav = useRef(null);
  useLayoutEffect(() => {
    const m = () => setFull(nav.current.clientWidth);
    m(); addEventListener('resize', m); return () => removeEventListener('resize', m);
  }, []);
  useEffect(() => {
    if (!open) return;
    const key = (e) => e.key === 'Escape' && setOpen(false);
    const out = (e) => !nav.current.contains(e.target) && setOpen(false);
    addEventListener('keydown', key); addEventListener('pointerdown', out);
    return () => { removeEventListener('keydown', key); removeEventListener('pointerdown', out); };
  }, [open]);
  return (
    <nav ref={nav} className={`nav ${className}`} aria-label="Main navigation">
      <Link to="/" className="brand tab">{site.name}</Link>
      <motion.div className="tab panel" initial={false} animate={{ width: open ? full : 150, right: open ? 0 : 12 }} transition={{ duration: 0.7, ease: EASE }}>
        <button className="toggle" onClick={() => setOpen(!open)} aria-expanded={open}>
          <span>{open ? 'Close' : 'Menu'}</span>
          <span className="bars"><motion.i animate={{ rotate: open ? 45 : 0, y: open ? 4 : 0 }} /><motion.i animate={{ rotate: open ? -45 : 0, y: open ? -4 : 0 }} /></span>
        </button>
        <AnimatePresence initial={false}>
          {open && (
            <motion.div className="drawer" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }} transition={{ duration: 0.6, ease: EASE }}>
              <ul style={{ width: full - 56 }}>
                {site.nav.map((l, i) => (
                  <motion.li key={l.label} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.6, delay: 0.12 + i * 0.06, ease: EASE }}>
                    <Link to={l.to} onClick={() => setOpen(false)}>{l.label}</Link>
                  </motion.li>
                ))}
              </ul>
              <div className="drawer-foot" style={{ width: full - 56 }}><a href={`mailto:${site.email}`}>{site.email}</a><a href={site.social[0].href} target="_blank" rel="noreferrer">Instagram ↗</a></div>
            </motion.div>
          )}
        </AnimatePresence>
      </motion.div>
    </nav>
  );
}
