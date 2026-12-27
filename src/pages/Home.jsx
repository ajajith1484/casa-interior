import { useEffect, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { AnimatePresence, motion, useMotionValue, useMotionValueEvent, useScroll, useSpring, useTransform } from 'motion/react';
import { home, projects, site } from '../data/site.js';
import Nav from '../components/Nav.jsx';
import Footer from '../components/Footer.jsx';
import { Icon, Stars } from '../components/Icons.jsx';
import { Label, Noise, Pill, PillSpan } from '../components/Ui.jsx';
import { Grow, Photo, Rise, ScrollText, Words } from '../components/Motion.jsx';
import { useTitle } from '../hooks/useTitle.js';

const EASE = [0.22, 1, 0.36, 1];

function Hero() {
  const ref = useRef(null);
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start start', 'end start'] });
  const drift = useTransform(scrollYProgress, [0, 1], [1, 1.07]);
  return (
    <section className="hero" ref={ref}>
      <div className="hero-frame">
        <motion.div className="fill" style={{ scale: drift }}>
          <motion.img className="cover" src={home.hero.image} alt="Dark red panelled double doors standing ajar" initial={{ opacity: 0, scale: 1 }} animate={{ opacity: 1, scale: 1.08 }} transition={{ opacity: { duration: 0.9 }, scale: { duration: 6, ease: 'easeOut' } }} fetchPriority="high" />
        </motion.div>
        <i className="hero-shade" /><i className="noise" style={{ opacity: 0.7 }} />
        <div className="hero-content">
          <motion.div className="hero-row" initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.9, delay: 0.25, ease: EASE }}>
            <p>{home.hero.text}</p><Pill to="/projects">{home.hero.cta}</Pill>
          </motion.div>
          <h1 className="wordmark" aria-label={site.name}>{[...site.name].map((c, i) => (
            <motion.span key={i} aria-hidden="true" initial={{ y: '40%', opacity: 0 }} animate={{ y: 0, opacity: 1 }} transition={{ duration: 0.9, delay: 0.1 + i * 0.03, ease: EASE }}>{c === ' ' ? <i className="gap" /> : c}</motion.span>
          ))}</h1>
        </div>
      </div>
      <Nav className="on-hero" />
    </section>
  );
}

function WorkCard({ p, slot }) {
  return (
    <article className={`work-${slot}`}>
      <Link className="work-card" to={`/projects/${p.slug}`}>
        <Photo src={p.tall || p.cover} alt={p.title} />
        <div className="meta">
          <div>
            <Words as="h3" text={p.title} className="h3" />
            <Rise className="info" y={14} delay={0.15}><span>{p.category}</span><i>|</i><span>{p.location}</span><i>|</i><span>{p.year}</span></Rise>
          </div>
          <span className="round"><span className="swap"><Icon name="turn" size={24} width={1.3} /><Icon name="turn" size={24} width={1.3} /></span></span>
        </div>
      </Link>
    </article>
  );
}

function Featured() {
  const f = home.featured; const p = projects.find((x) => x.slug === f.slug);
  const ref = useRef(null);
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start end', 'center center'] });
  const frame = useTransform(scrollYProgress, [0, 0.75], [0.86, 1]); const inner = useTransform(scrollYProgress, [0, 0.75], [1.15, 1]);
  return (
    <section className="featured" ref={ref}>
      <motion.div className="featured-card" style={{ scale: frame }}>
        <Link to={`/projects/${p.slug}`}>
          <motion.div className="fill" style={{ scale: inner }}><img className="cover" src={p.cover} alt="" loading="lazy" /></motion.div>
          <i className="dim" /><i className="noise" style={{ opacity: 0.5 }} />
          <div className="featured-text"><Label>{f.label}</Label><Words text={f.title} className="display" /><Rise as="p" className="body">{f.text}</Rise><Rise delay={0.1}><PillSpan>{f.cta}</PillSpan></Rise></div>
        </Link>
      </motion.div>
    </section>
  );
}

const Check = ({ children }) => <li><span className="tick"><Icon name="up" size={11} width={2} /></span>{children}</li>;

function Expertise() {
  const e = home.expertise;
  return (
    <section className="block" id="expertise">
      <Head d={e} />
      <div className="cards">
        <Grow className="card card-photo"><img className="cover" src={e.photo} alt="Living room with a wide view of hills at dusk" loading="lazy" /><i className="noise" style={{ opacity: 0.5 }} /><i className="low" /><h3>{e.photoText}</h3></Grow>
        {e.cards.map((c, i) => (
          <Grow key={c.title} className="card" delay={(i + 1) % 2 * 0.1}>
            <Noise o={0.1} /><div><img className="swatch" src={c.image} alt="" loading="lazy" /><h3 className="h3">{c.title}</h3></div>
            <ul className="checks">{c.items.map((x) => <Check key={x}>{x}</Check>)}</ul>
          </Grow>
        ))}
      </div>
    </section>
  );
}

function Head({ d, narrow }) {
  return (
    <header className={`head ${narrow ? 'narrow' : ''}`}>
      <div><Label>{d.label}</Label><Words text={d.title} className="h2" /></div>
      <Rise as="p" className="body" delay={0.15}>{d.text}</Rise>
    </header>
  );
}

function Process() {
  const d = home.process; const ref = useRef(null); const [at, setAt] = useState(0);
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start 0.6', 'end 0.6'] });
  const fill = useSpring(scrollYProgress, { stiffness: 120, damping: 26 });
  useMotionValueEvent(scrollYProgress, 'change', (v) => setAt(Math.min(2, Math.max(0, Math.floor(v * 3)))));
  return (
    <section className="process">
      <Noise o={0.1} />
      <Head d={d} />
      <div className="process-grid">
        <div className="process-photo"><Rise className="process-frame">
          {d.steps.map((s, i) => <motion.img key={s.image} className="cover" src={s.image} alt={s.title} loading="lazy" initial={false} animate={{ opacity: at === i ? 1 : 0, scale: at === i ? 1 : 1.05 }} transition={{ duration: 0.8, ease: EASE }} />)}
        </Rise></div>
        <div className="steps" ref={ref}>
          <i className="rail" /><motion.i className="rail-fill" style={{ scaleY: fill }} />
          {d.steps.map((s, i) => (
            <div className="step" key={s.title}>
              <span className={`marker ${at === i ? 'on' : ''}`}><Icon name={s.icon} width={1.8} /></span>
              <motion.article initial={false} animate={{ opacity: at === i ? 1 : 0.42 }} transition={{ duration: 0.5 }}>
                <small>0{i + 1}</small><h3 className="h3">{s.title}</h3><p>{s.text}</p>
                <img className="step-img" src={s.image} alt="" loading="lazy" />
                {s.list && <ul>{s.list.map((x) => <li key={x}>{x}<span className="tick"><Icon name="up" size={11} width={2} /></span></li>)}</ul>}
              </motion.article>
            </div>
          ))}
        </div>
      </div>
      <Rise className="center"><Pill to="/contact">{d.cta}</Pill></Rise>
    </section>
  );
}

function Testimonials() {
  const d = home.words; const [i, setI] = useState(0); const [hold, setHold] = useState(false); const n = d.quotes.length; const q = d.quotes[i];
  useEffect(() => {
    if (hold || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const t = setTimeout(() => setI((i + 1) % n), 6000); return () => clearTimeout(t);
  }, [i, hold, n]);
  const fade = { initial: { opacity: 0 }, animate: { opacity: 1 }, exit: { opacity: 0 }, transition: { duration: 0.6 } };
  return (
    <section className="block">
      <Head d={d} narrow />
      <div onMouseEnter={() => setHold(true)} onMouseLeave={() => setHold(false)} onFocus={() => setHold(true)} onBlur={() => setHold(false)}>
        <div className="words">
          <div className="portrait">
            <AnimatePresence><motion.img key={q.image} className="cover" src={q.image} alt="" initial={{ opacity: 0, scale: 1.06 }} animate={{ opacity: 1, scale: 1 }} exit={{ opacity: 0 }} transition={{ duration: 0.8, ease: EASE }} /></AnimatePresence>
            <div className="who"><AnimatePresence mode="wait"><motion.div key={i} {...fade} transition={{ duration: 0.25 }}><h3 className="h3">{q.name}</h3><p>{q.project}</p></motion.div></AnimatePresence></div>
          </div>
          <div className="quote">
            <Noise o={0.1} />
            <div className="quote-top"><Stars /><small>0{i + 1} / 0{n}</small></div>
            <div className="quote-text" aria-live={hold ? 'polite' : 'off'}><AnimatePresence mode="wait"><motion.blockquote key={i} initial={{ opacity: 0, y: 16 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -10 }} transition={{ duration: 0.4, ease: EASE }}>{q.quote}</motion.blockquote></AnimatePresence></div>
            <div className="arrows"><button className="round flip" aria-label="Previous quote" onClick={() => setI((i + n - 1) % n)}><Icon name="turn" size={24} width={1.3} /></button><button className="round" aria-label="Next quote" onClick={() => setI((i + 1) % n)}><Icon name="turn" size={24} width={1.3} /></button></div>
          </div>
        </div>
        <div className="clients">{d.quotes.map((c, k) => (
          <button key={c.name} className={k === i ? 'on' : ''} onClick={() => setI(k)} aria-label={`Show the quote from ${c.name}`} aria-pressed={k === i}>
            <span className="client"><img src={c.image} alt="" /><span><b>{c.name}</b><small>{c.project}</small></span></span>
            <span className="track">{k === i && <motion.i key={`${i}-${hold}`} initial={{ width: hold ? '100%' : 0 }} animate={{ width: '100%' }} transition={{ duration: hold ? 0 : 6, ease: 'linear' }} />}</span>
          </button>
        ))}</div>
      </div>
    </section>
  );
}

function Principle({ p, i }) {
  const [on, setOn] = useState(false); const x = useMotionValue(0); const y = useMotionValue(0);
  const sx = useSpring(x, { stiffness: 140, damping: 18 }); const sy = useSpring(y, { stiffness: 140, damping: 18 });
  const move = (e) => { const r = e.currentTarget.getBoundingClientRect(); x.set((e.clientX - r.left - r.width / 2) * 0.12); y.set((e.clientY - r.top - r.height / 2) * 0.3); };
  return (
    <Rise className="principle" delay={i * 0.08} onMouseEnter={() => setOn(true)} onMouseLeave={() => setOn(false)} onMouseMove={move}>
      <h3 className="h3">{p.title}</h3><p>{p.text}</p>
      <motion.div className="peek" style={{ x: sx, y: sy }} initial={false} animate={{ opacity: on ? 1 : 0, scale: on ? 1 : 0.92, rotate: on ? 0 : -2 }} transition={{ duration: 0.45, ease: EASE }}><img className="cover" src={p.image} alt="" loading="lazy" /></motion.div>
    </Rise>
  );
}

export default function Home() {
  useTitle('Casa Interior: interior design studio');
  const s = home.studio; const c = home.cta; const list = projects.slice(0, 4);
  return (
    <>
      <main>
        <Hero />
        <section className="studio" id="studio"><div className="studio-card"><Label>{s.label}</Label><Words text={s.title} className="h2" /><ScrollText text={s.text} className="studio-text" /></div></section>
        <section className="block" id="projects"><Head d={home.work} />
          <div className="work">{list.map((p, i) => <WorkCard key={p.slug} p={p} slot={i + 1} />)}</div>
        </section>
        <Featured />
        <Expertise />
        <Process />
        <Testimonials />
        <section className="block" id="philosophy"><Head d={home.philosophy} /><div className="principles">{home.philosophy.items.map((p, i) => <Principle key={p.title} p={p} i={i} />)}</div></section>
        <section className="cta">
          <div className="cta-card"><Label>{c.label}</Label><Words text={c.title} className="h2" /><Rise as="p" className="body">{c.text}</Rise><Rise delay={0.1}><Pill to="/contact">{c.button}</Pill></Rise></div>
          <Grow className="cta-photo"><img className="cover" src={c.image} alt="Hall with tall windows and a curved staircase" loading="lazy" /><i className="noise" style={{ opacity: 0.5 }} /></Grow>
        </section>
      </main>
      <Footer />
    </>
  );
}
