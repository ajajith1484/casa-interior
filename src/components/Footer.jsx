import { useRef } from 'react';
import { Link } from 'react-router-dom';
import { motion, useScroll, useTransform } from 'motion/react';
import { footer, site } from '../data/site.js';
import { Label } from './Ui.jsx';
import { Rise, Words } from './Motion.jsx';

export default function Footer() {
  const ref = useRef(null);
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start end', 'end end'] });
  const y = useTransform(scrollYProgress, [0.5, 1], [90, 0]);
  return (
    <footer className="footer" ref={ref}>
      <div className="foot-top">
        <div className="foot-lead">
          <Label>{footer.label}</Label>
          <Words text={footer.title} className="h2" />
          <Rise><a className="under" href={`mailto:${site.email}`}>{site.email} ↗</a></Rise>
        </div>
        <div className="foot-links">
          <Rise as="nav" aria-label="Footer"><small>NAVIGATE</small>{site.nav.map((l) => <Link className="under" key={l.label} to={l.to}>{l.label}</Link>)}</Rise>
          <Rise delay={0.08}><small>SOCIAL</small>{site.social.map((l) => <a className="under" key={l.label} href={l.href} target="_blank" rel="noreferrer">{l.label}</a>)}</Rise>
          <Rise delay={0.16}><small>STUDIO</small><p>{site.address[0]}<br />{site.address[1]}</p><small>{site.hours}</small></Rise>
        </div>
      </div>
      <Rise className="foot-line"><small>© {new Date().getFullYear()} {site.name}</small><small>{footer.line}</small><small>{footer.end}</small></Rise>
      <div className="foot-mark" aria-hidden="true"><motion.span style={{ y }}>{site.name}</motion.span></div>
    </footer>
  );
}
