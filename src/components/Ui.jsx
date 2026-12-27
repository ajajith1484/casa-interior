import { Link } from 'react-router-dom';
import { motion } from 'motion/react';
import { Icon } from './Icons.jsx';

export const Label = ({ children, className = '' }) => (
  <motion.p className={`label ${className}`} initial={{ opacity: 0 }} whileInView={{ opacity: 1 }} viewport={{ once: true }} transition={{ duration: 0.8 }}>{children}</motion.p>
);
const Inner = ({ children }) => <><span>{children}</span><span className="dot"><span className="swap"><Icon name="turn" /><Icon name="turn" /></span></span></>;
export const Pill = ({ to, children, button, ...rest }) => button
  ? <button className="pill big" {...rest}><Inner>{children}</Inner></button>
  : <Link className="pill" to={to} {...rest}><Inner>{children}</Inner></Link>;
export const PillSpan = ({ children }) => <span className="pill"><Inner>{children}</Inner></span>;
export const Noise = ({ o }) => <i className="noise" style={o ? { opacity: o, mixBlendMode: 'normal' } : undefined} />;
