import { lazy } from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { AnimatePresence } from 'framer-motion';
import { AuthProvider } from './contexts/AuthContext';
import Layout from './components/Layout/Layout';
import ClientPage from './pages/ClientPage';
import RecruiterPage from './pages/RecruiterPage';
import HarmonifyCasePage from './pages/HarmonifyCasePage';
import NotFoundPage from './pages/NotFoundPage';
import ProtectedRoute from './components/ProtectedRoute/ProtectedRoute';

// Área privada: só baixa quando é aberta, para não pesar para quem visita o site
const DashboardPage = lazy(() => import('./pages/DashboardPage'));
const NotesPage = lazy(() => import('./pages/NotesPage'));
const BooksPage = lazy(() => import('./pages/BooksPage'));
const ResetPasswordPage = lazy(() => import('./pages/ResetPasswordPage'));

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <AnimatePresence mode="wait">
          <Routes>
            <Route path="/" element={<Layout />}>
              <Route index element={<RecruiterPage />} />
              <Route path="client" element={<ClientPage />} />
              <Route path="dashboard" element={
                <ProtectedRoute>
                  <DashboardPage />
                </ProtectedRoute>
              } />
              <Route path="notes" element={
                <ProtectedRoute>
                  <NotesPage />
                </ProtectedRoute>
              } />
              <Route path="books" element={
                <ProtectedRoute>
                  <BooksPage />
                </ProtectedRoute>
              } />
              <Route path="reset-password" element={<ResetPasswordPage />} />
              <Route path="case/harmonify" element={<HarmonifyCasePage />} />
              <Route path="*" element={<NotFoundPage />} />
            </Route>
          </Routes>
        </AnimatePresence>
      </AuthProvider>
    </BrowserRouter>
  );
}

export default App;
