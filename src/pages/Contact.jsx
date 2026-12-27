import { useState } from 'react';
import { contact, site } from '../data/site.js';
import Nav from '../components/Nav.jsx';
import Footer from '../components/Footer.jsx';
import { Label, Noise, Pill } from '../components/Ui.jsx';
import { Photo, Rise, Words } from '../components/Motion.jsx';
import { useTitle } from '../hooks/useTitle.js';

const fields = [
  ['first', 'FIRST NAME', 'Asha', 'text', 'given-name', true], ['last', 'LAST NAME', 'Rao', 'text', 'family-name', true],
  ['email', 'EMAIL ADDRESS', 'you@example.com', 'email', 'email', true], ['phone', 'PHONE NUMBER', 'Optional', 'tel', 'tel', false],
  ['place', 'PROJECT LOCATION', 'Town or city', 'text', 'off', false], ['budget', 'ESTIMATED BUDGET', 'A rough range is fine', 'text', 'off', false],
];

export default function Contact() {
  useTitle('Contact | Casa Interior');
  const [state, setState] = useState('');
  const send = async (e) => {
    e.preventDefault();
    if (!site.formEndpoint) { setState('This form is not connected yet, so nothing was sent.'); return; }
    setState('Sending…');
    try {
      const r = await fetch(site.formEndpoint, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(e.target) });
      if (!r.ok) throw new Error(); e.target.reset(); setState('Thank you. Your enquiry has been sent.');
    } catch { setState(`That did not go through. Please write to ${site.email}.`); }
  };
  return (
    <div className="grey">
      <Nav className="on-contact" />
      <main className="contact">
        <div className="shell">
          <div className="form-side">
            <Noise o={0.1} />
            <Label>{contact.label}</Label>
            <div><Words as="h1" text={contact.title} className="h2" /><Rise as="p" className="body" delay={0.2}>{contact.text}</Rise></div>
            <Rise as="form" delay={0.3} onSubmit={send}>
              <div className="fields">{fields.map(([n, l, ph, type, ac, req]) => <label key={n}><small>{l}</small><input name={n} type={type} placeholder={ph} autoComplete={ac} required={req} /></label>)}</div>
              <label><small>TELL US ABOUT YOUR PROJECT</small><textarea name="message" placeholder="What is the space, and what should change?" required /></label>
              <Pill button type="submit">Send enquiry</Pill>
              <p className="status" role="status">{state}</p>
            </Rise>
          </div>
          <aside className="visual"><Photo src={contact.image} alt="Design desk under a large pendant lamp" eager /><i className="low" />
            <p className="visual-top">{site.name}</p>
            <div className="visual-low"><Words text={contact.statement} className="h3" /><div><p>{site.name}<small>{contact.note}</small></p><small>{contact.reply}</small></div></div>
          </aside>
        </div>
      </main>
      <Footer />
    </div>
  );
}
