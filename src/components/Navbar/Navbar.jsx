import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import LanguageToggle from '../LanguageToggle/LanguageToggle';
import ModeToggle from '../ModeToggle/ModeToggle';
import { useAuth } from '../../contexts/AuthContext';
import styles from './Navbar.module.css';

export default function Navbar() {
  const { t } = useTranslation();
  const { user } = useAuth();

  return (
    <nav className={styles.navbar}>
      <Link to="/" className={styles.logo}>
        FG
      </Link>

      <ModeToggle />

      <div className={styles.rightSection}>
        <LanguageToggle />
        {user && (
          <Link to="/dashboard" className={styles.loginBtn} aria-label={t('a11y.dashboard')}>
            ⚙️
          </Link>
        )}
      </div>
    </nav>
  );
}
