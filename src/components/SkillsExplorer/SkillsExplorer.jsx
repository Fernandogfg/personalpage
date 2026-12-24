import { useState } from 'react';
import { motion } from 'framer-motion';
import { useTranslation } from 'react-i18next';
import { skills } from '../../data/skills';
import { projects } from '../../data/projects';
import styles from './SkillsExplorer.module.css';

const byId = Object.fromEntries(projects.map((p) => [p.id, p]));
const categories = ['frontend', 'backend', 'tools'];

export default function SkillsExplorer() {
  const { t, i18n } = useTranslation();
  const [active, setActive] = useState(null);
  const titleOf = (p) => (i18n.language === 'en' && p.titleEn) || p.title;

  return (
    <div>
      <p className={styles.hint} id="skills-filter-label">{t('skills.filter_label')}</p>
      <div className={styles.filters} role="group" aria-labelledby="skills-filter-label">
        <button
          type="button"
          className={`${styles.filter} ${active === null ? styles.filterActive : ''}`}
          aria-pressed={active === null}
          onClick={() => setActive(null)}
        >
          {t('skills.all')}
        </button>
        {projects.map((p) => (
          <button
            key={p.id}
            type="button"
            className={`${styles.filter} ${active === p.id ? styles.filterActive : ''}`}
            aria-pressed={active === p.id}
            onClick={() => setActive(active === p.id ? null : p.id)}
          >
            {titleOf(p)}
          </button>
        ))}
      </div>

      <div className={styles.columns}>
        {categories.map((key, i) => (
          <motion.div
            key={key}
            className={styles.panel}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: i * 0.1 }}
          >
            <h3 className={styles.panelTitle}>{t(`skills.${key}`)}</h3>
            <ul className={styles.list}>
              {skills[key].map((skill) => {
                const used = active !== null && skill.projects.includes(active);
                const dimmed = active !== null && !used;
                return (
                  <li
                    key={skill.name}
                    className={`${styles.skill} ${used ? styles.used : ''} ${dimmed ? styles.dimmed : ''}`}
                  >
                    <span className={styles.name}>{skill.name}</span>
                    <span className={styles.where}>
                      {skill.projects.length > 0
                        ? skill.projects.map((id) => titleOf(byId[id])).join(' · ')
                        : t('skills.no_project')}
                    </span>
                  </li>
                );
              })}
            </ul>
          </motion.div>
        ))}
      </div>
    </div>
  );
}
