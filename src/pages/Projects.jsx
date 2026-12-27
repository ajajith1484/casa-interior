import { Link } from 'react-router-dom';
import { projects } from '../data/site.js';
import Nav from '../components/Nav.jsx';
import Footer from '../components/Footer.jsx';
import { PillSpan } from '../components/Ui.jsx';
import { Photo, Rise, Words } from '../components/Motion.jsx';
import { useTitle } from '../hooks/useTitle.js';

export default function Projects() {
  useTitle('Projects | Casa Interior');
  return (
    <div className="grey">
      <Nav className="on-projects" />
      <main className="projects">
        <Words as="h1" text="ALL PROJECTS" className="h2" />
        {projects.map((p, i) => (
          <Link className="project-row" key={p.slug} to={`/projects/${p.slug}`}>
            <div className="pair"><Photo src={p.cover} alt={p.title} eager={i === 0} /><Photo src={p.second} alt="" delay={0.1} eager={i === 0} /></div>
            <Words as="h2" text={p.title} className="h3" />
            <Rise className="facts">
              <dl><div><dt>CATEGORY</dt><dd>{p.category}</dd></div><div><dt>SCOPE</dt><dd>{p.scope}</dd></div><div><dt>LOCATION</dt><dd>{p.location}</dd></div></dl>
              <PillSpan>{p.cta}</PillSpan>
            </Rise>
          </Link>
        ))}
      </main>
      <Footer />
    </div>
  );
}
