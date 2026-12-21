import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { projects } from '../data/projects';
import styles from './HarmonifyCasePage.module.css';

const project = projects.find((p) => p.title === 'Harmonify');

export default function HarmonifyCasePage() {
  const { t } = useTranslation();
  const list = (key) => t(`case_harmonify.${key}`, { returnObjects: true });

  return (
    <div className={styles.backdrop}>
      <article className={styles.page}>
        <Link to="/#projects" className={styles.back}>← {t('case_harmonify.back')}</Link>

        <header className={styles.header}>
          <h1 className={styles.title}>Harmonify</h1>
          <p className={styles.lead}>{t('case_harmonify.lead')}</p>
          <a href={project.demo} target="_blank" rel="noopener noreferrer" className="btn btn-primary">
            {t('case_harmonify.visit')}
          </a>
        </header>

        <img src={project.image} alt="Harmonify" className={styles.cover} />

        <dl className={styles.facts}>
          {list('facts').map((fact) => (
            <div key={fact.label}>
              <dt>{fact.label}</dt>
              <dd>{fact.value}</dd>
            </div>
          ))}
        </dl>

        <section className={styles.block}>
          <h2>{t('case_harmonify.problem_title')}</h2>
          <p>{t('case_harmonify.problem')}</p>
        </section>

        <section className={styles.block}>
          <h2>{t('case_harmonify.built_title')}</h2>
          <div className={styles.grid}>
            {list('built').map((item) => (
              <div key={item.title}>
                <h3>{item.title}</h3>
                <p>{item.text}</p>
              </div>
            ))}
          </div>
        </section>

        <section className={`${styles.block} ${styles.highlight}`}>
          <h2>{t('case_harmonify.hard_title')}</h2>
          <p>{t('case_harmonify.hard_intro')}</p>
          <ul className={styles.decisions}>
            {list('hard').map((item) => (
              <li key={item.title}>
                <h3>{item.title}</h3>
                <p>{item.text}</p>
              </li>
            ))}
          </ul>
        </section>

        <section className={styles.block}>
          <h2>{t('case_harmonify.next_title')}</h2>
          <p>{t('case_harmonify.next')}</p>
        </section>

        <section className={styles.block}>
          <h2>{t('case_harmonify.stack_title')}</h2>
          <p>{[...project.tags, 'BullMQ', 'Redis', 'Docker'].join(' · ')}</p>
        </section>
      </article>
    </div>
  );
}
