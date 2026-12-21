import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import pt from './pt.json';
import en from './en.json';

const STORAGE_KEY = 'lang';

// Usa a última escolha da pessoa; sem escolha, segue o idioma do navegador.
function detectLanguage() {
  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved === 'pt' || saved === 'en') return saved;
  } catch {
    // armazenamento bloqueado: segue para o idioma do navegador
  }
  return navigator.language?.toLowerCase().startsWith('pt') ? 'pt' : 'en';
}

const applyToDocument = (lng) => {
  document.documentElement.lang = lng === 'pt' ? 'pt-BR' : 'en';
};

i18n.use(initReactI18next).init({
  resources: {
    pt: { translation: pt },
    en: { translation: en },
  },
  lng: detectLanguage(),
  fallbackLng: 'pt',
  interpolation: { escapeValue: false },
});

applyToDocument(i18n.language);
i18n.on('languageChanged', applyToDocument);

export function chooseLanguage(lng) {
  try {
    localStorage.setItem(STORAGE_KEY, lng);
  } catch {
    // sem armazenamento, a escolha vale só para esta visita
  }
  return i18n.changeLanguage(lng);
}

export default i18n;
