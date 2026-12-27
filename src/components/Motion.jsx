import { useRef } from 'react';
import { motion, useScroll, useTransform } from 'motion/react';

const EASE = [0.22, 1, 0.36, 1];
const once = { once: true, amount: 0.2 };

/** Heading whose words rise and fade in one after another. Pass an array for fixed line breaks. */
export function Words({ text, as = 'h2', className = '', delay = 0 }) {
  const Tag = motion[as];
  const lines = [].concat(text);
  let n = 0;
  return (
    <Tag className={className} initial="off" whileInView="on" viewport={{ once: true, amount: 0.4 }} aria-label={lines.join(' ')}>
      {lines.map((line, l) => (
        <span className="line" key={l} aria-hidden="true">
          {line.split(' ').map((w, i) => (
            <span key={i}>
              <motion.span className="word" custom={n++} variants={{
                off: { opacity: 0, y: 22, filter: 'blur(4px)' },
                on: (k) => ({ opacity: 1, y: 0, filter: 'blur(0px)', transition: { duration: 0.8, delay: delay + k * 0.06, ease: EASE } }),
              }}>{w}</motion.span>{' '}
            </span>
          ))}
        </span>
      ))}
    </Tag>
  );
}

function Char({ p, a, b, c }) {
  const opacity = useTransform(p, [a, b], [0.18, 1]);
  return <motion.span style={{ opacity }}>{c}</motion.span>;
}
/** Paragraph that lights up letter by letter as it moves through the screen. */
export function ScrollText({ text, className }) {
  const ref = useRef(null);
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start 0.85', 'end 0.5'] });
  let i = 0;
  return (
    <p ref={ref} className={className} aria-label={text}>
      {text.split(' ').map((w, k) => (
        <span key={k} aria-hidden="true"><span className="nowrap">{[...w].map((c) => {
          const s = i++ / text.length;
          return <Char key={s} p={scrollYProgress} a={s * 0.92} b={s * 0.92 + 0.08} c={c} />;
        })}</span>{' '}</span>
      ))}
    </p>
  );
}

export function Rise({ children, className, y = 20, delay = 0, as = 'div', ...rest }) {
  const Tag = motion[as];
  return <Tag className={className} initial={{ opacity: 0, y }} whileInView={{ opacity: 1, y: 0 }} viewport={once} transition={{ duration: 0.8, delay, ease: EASE }} {...rest}>{children}</Tag>;
}

export function Grow({ children, className, delay = 0 }) {
  return <motion.div className={className} initial={{ opacity: 0, scale: 0.95 }} whileInView={{ opacity: 1, scale: 1 }} viewport={once} transition={{ duration: 0.9, delay, ease: EASE }}>{children}</motion.div>;
}

/** Image frame that slides up while the picture inside settles from 108% to 100%. */
export function Photo({ src, alt, className = '', delay = 0, eager }) {
  return (
    <motion.figure className={`photo ${className}`} initial="off" whileInView="on" viewport={{ once: true, amount: 0.12 }}
      variants={{ off: { opacity: 0, y: 60 }, on: { opacity: 1, y: 0 } }} transition={{ duration: 1, delay, ease: EASE }}>
      <motion.div className="fill" variants={{ off: { scale: 1.08 }, on: { scale: 1 } }} transition={{ duration: 1.5, delay, ease: EASE }}>
        <img src={src} alt={alt} loading={eager ? 'eager' : 'lazy'} />
      </motion.div>
      <i className="noise" />
    </motion.figure>
  );
}
