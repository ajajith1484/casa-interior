import { useEffect, useLayoutEffect } from 'react';
import { Route, Routes, useLocation } from 'react-router-dom';
import Lenis from 'lenis';
import 'lenis/dist/lenis.css';
import { MotionConfig } from 'motion/react';
import Home from './pages/Home.jsx';
import Projects from './pages/Projects.jsx';
import Project from './pages/Project.jsx';
import Contact from './pages/Contact.jsx';
import NotFound from './pages/NotFound.jsx';

let lenis;
function SmoothScroll() {
  const { pathname, hash, key } = useLocation();
  useEffect(() => {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    lenis = new Lenis({ autoRaf: true, lerp: 0.1 });
    return () => { lenis.destroy(); lenis = null; };
  }, []);
  useLayoutEffect(() => {
    if (!hash) { lenis?.scrollTo(0, { immediate: true, force: true }); window.scrollTo(0, 0); return; }
    const t = setTimeout(() => {
      const el = document.getElementById(hash.slice(1));
      if (el) lenis ? lenis.scrollTo(el, { duration: 1.2 }) : el.scrollIntoView();
    }, 60);
    return () => clearTimeout(t);
  }, [pathname, hash, key]);
  return null;
}

export default function App() {
  const { pathname } = useLocation();
  return (
    <MotionConfig reducedMotion="user">
      <SmoothScroll />
      <Routes key={pathname}>
        <Route path="/" element={<Home />} />
        <Route path="/projects" element={<Projects />} />
        <Route path="/projects/:slug" element={<Project />} />
        <Route path="/contact" element={<Contact />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </MotionConfig>
  );
}
