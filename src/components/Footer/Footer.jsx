import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import SocialLinks from '../SocialLinks/SocialLinks';
import LoginModal from '../LoginModal/LoginModal';
import { useAuth } from '../../contexts/AuthContext';
import styles from './Footer.module.css';

export default function Footer() {
  const { t } = useTranslation();
  const { user } = useAuth();
  const navigate = useNavigate();
  const [loginOpen, setLoginOpen] = useState(false);
  const year = new Date().getFullYear();

  return (
    <footer className={styles.footer}>
      <div className={styles.container}>
        <SocialLinks />
        <p className={styles.text}>
          {t('footer.made_with')} <span className={styles.heart}>❤</span> {t('footer.by')}
        </p>
        <p className={styles.copyright}>© {year}</p>
        <button
          type="button"
          className={styles.privateLink}
          onClick={() => (user ? navigate('/dashboard') : setLoginOpen(true))}
        >
          {t('footer.private')}
        </button>
      </div>
      <LoginModal isOpen={loginOpen} onClose={() => setLoginOpen(false)} />
    </footer>
  );
}
