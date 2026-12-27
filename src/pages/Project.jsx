import { useRef, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { motion, useMotionValueEvent, useScroll, useTransform } from 'motion/react';
import { projects } from '../data/site.js';
import Nav from '../components/Nav.jsx';
import NotFound from './NotFound.jsx';
import { Photo } from '../components/Motion.jsx';
import { useTitle } from '../hooks/useTitle.js';

function Progress({ target }) {
  const { scrollYProgress } = useScroll({ target, offset: ['start start', 'end end'] });
  const [n, setN] = useState(0);
  useMotionValueEvent(scrollYProgress, 'change', (v) => setN(Math.round(v * 100)));
  const left = useTransform(scrollYProgress, (v) => `${v * 100}%`); const x = useTransform(scrollYProgress, (v) => `${-v * 100}%`);
  return <div className="progress" aria-hidden="true"><motion.span style={{ left, x }}>{n}%</motion.span><i><motion.b style={{ scaleX: scrollYProgress }} /></i></div>;
}

function Detail({ p }) {
  const main = useRef(null);
  useTitle(`${p.title} | Casa Interior`);
  const item = { off: { opacity: 0, y: 16 }, on: { opacity: 1, y: 0, transition: { duration: 0.8, ease: [0.22, 1, 0.36, 1] } } };
  return (
    <>
      <Nav className="on-project" />
      <main className="project" ref={main}>
        <aside>
          <motion.div className="details" initial="off" animate="on" variants={{ on: { transition: { staggerChildren: 0.1, delayChildren: 0.15 } } }}>
            <motion.h1 className="h3" variants={item}>{p.title}</motion.h1>
            {[['DESCRIPTION', p.text], ['FOCUS', p.scope], ['LOCATION', p.location], ['YEAR', p.year]].map(([k, v]) => <motion.div key={k} variants={item}><small>{k}</small><p>{v}</p></motion.div>)}
          </motion.div>
          <Progress target={main} />
        </aside>
        <div className="gallery">{p.gallery.map((g, i) => <Photo key={g} src={g} alt={`${p.title}, view ${i + 1}`} eager={i === 0} delay={i === 0 ? 0.35 : 0} />)}</div>
      </main>
      <div className="reveal-space" aria-hidden="true" />
      <Link to="/projects" className="reveal" aria-label="Back to all projects">
        <span className="back">BACK TO</span>
        <span className="ticker"><span>{[0, 1, 2, 3].map((k) => <b key={k}>All projects</b>)}</span></span>
      </Link>
    </>
  );
}

export default function Project() {
  const { slug } = useParams();
  const p = projects.find((x) => x.slug === slug);
  return p ? <Detail p={p} /> : <NotFound />;
}
