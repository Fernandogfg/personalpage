import { useTranslation } from 'react-i18next';
import { chooseLanguage } from '../../i18n';
import styles from './LanguageToggle.module.css';

export default function LanguageToggle() {
  const { t, i18n } = useTranslation();

  const handleToggle = () => {
    chooseLanguage(i18n.language === 'pt' ? 'en' : 'pt');
  };

  const isPT = i18n.language === 'pt';

  return (
    <button className={styles.toggle} onClick={handleToggle} aria-label={t('a11y.language')}>
      <span className={isPT ? styles.active : styles.inactive}>PT</span>
      <span className={styles.divider}>/</span>
      <span className={!isPT ? styles.active : styles.inactive}>EN</span>
    </button>
  );
}
