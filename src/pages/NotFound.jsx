import Nav from '../components/Nav.jsx';
import { Label, Pill } from '../components/Ui.jsx';
import { Rise, Words } from '../components/Motion.jsx';
import { useTitle } from '../hooks/useTitle.js';

export default function NotFound() {
  useTitle('Page not found | Casa Interior');
  return <div className="grey"><Nav className="on-contact" /><main className="lost"><Label>404*</Label><Words as="h1" text="This door leads nowhere." className="h2" /><Rise><Pill to="/">Back to the start</Pill></Rise></main></div>;
}
