import { useState, useCallback, useEffect } from 'react';
import { useOffline } from './hooks/useOffline';
import { OfflineBanner } from './components/OfflineBanner';
import { useLocation } from './hooks/useLocation';
import { NotificationCenter } from './components/NotificationCenter';
import { getDecisionHistory } from './lib/decisionTransformer';

import { OnboardingScreen } from './screens/OnboardingScreen';
import Home from './screens/Home';
import IrrigationScreen from './screens/Irrigation';
import CropDoctor from './screens/CropDoctor';
import WeatherAlertScreen from './screens/WeatherAlert';
import PMFBYInsurance from './screens/PMFBYInsurance';
import FarmerProfile from './screens/FarmerProfile';
import VoiceAsk from './screens/VoiceAsk';

import { Home as HomeIcon, Droplets, Leaf, ShieldCheck, User, Mic, ArrowLeft, Bell } from 'lucide-react';

const SCREENS = {
  home: { label: { en: 'Home', mr: 'मुख्यपृष्ठ', hi: 'होम' }, icon: HomeIcon },
  irrigation: { label: { en: 'Irrigation', mr: 'सिंचन', hi: 'सिंचाई' }, icon: Droplets },
  disease: { label: { en: 'Crop Doctor', mr: 'क्रॉप डॉक्टर', hi: 'क्रॉप डॉक्टर' }, icon: Leaf },
  insurance: { label: { en: 'PMFBY', mr: 'पीक विमा', hi: 'फसल बीमा' }, icon: ShieldCheck },
  profile: { label: { en: 'My Farm', mr: 'माझे शेत', hi: 'मेरा खेत' }, icon: User },
  voice: { label: { en: 'Ask', mr: 'विचारा', hi: 'पूछें' }, icon: Mic },
};

const NAV_ITEMS = ['home', 'irrigation', 'disease', 'insurance', 'profile'];

function getStoredLang() {
  try { return localStorage.getItem('kp_lang') || 'en'; } catch { return 'en'; }
}

function getStoredFarmer() {
  try {
    const raw = localStorage.getItem('kp_farmer');
    if (!raw || raw === 'undefined' || raw === 'null') return null;
    const parsed = JSON.parse(raw);
    return typeof parsed === 'object' && parsed !== null ? parsed : null;
  } catch {
    return null;
  }
}

export default function App() {
  const [farmer, setFarmer] = useState(getStoredFarmer());
  const [screen, setScreen] = useState('home');
  const [screenParams, setScreenParams] = useState({});
  const [lang, setLang] = useState(getStoredLang());
  const [isNotificationOpen, setIsNotificationOpen] = useState(false);
  const [unreadCount, setUnreadCount] = useState(0);

  const isOffline = useOffline();
  const { coords } = useLocation();

  useEffect(() => {
    const history = getDecisionHistory();
    setUnreadCount(history.length);
  }, [screen, isNotificationOpen]);

  const navigate = useCallback((to, params = {}) => {
    setScreen(to);
    setScreenParams(params);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, []);

  const changeLang = (l) => {
    setLang(l);
    try { localStorage.setItem('kp_lang', l); } catch {}
  };

  const handleVoiceResult = useCallback(() => {
    navigate('voice');
  }, [navigate]);

  // First launch onboarding check (§2)
  if (!farmer) {
    return (
      <OnboardingScreen
        lang={lang}
        onComplete={(newFarmerProfile) => {
          setFarmer(newFarmerProfile);
          setScreen('home');
        }}
      />
    );
  }

  const renderScreen = () => {
    const horizon = screenParams.horizon || 'act';
    switch (screen) {
      case 'home':
        return <Home lang={lang} farmer={farmer} onNavigate={navigate} onVoiceResult={handleVoiceResult} />;
      case 'irrigation':
        return <IrrigationScreen lang={lang} horizon={horizon} onVoiceResult={handleVoiceResult} />;
      case 'disease':
        return <CropDoctor lang={lang} />;
      case 'weather':
        return <WeatherAlertScreen lang={lang} onVoiceResult={handleVoiceResult} />;
      case 'insurance':
        return <PMFBYInsurance lang={lang} />;
      case 'profile':
        return (
          <FarmerProfile
            farmer={farmer}
            lang={lang}
            onChangeLang={changeLang}
            onNavigate={navigate}
            onLogout={() => setFarmer(null)}
          />
        );
      case 'voice':
        return <VoiceAsk lang={lang} />;
      default:
        return <Home lang={lang} farmer={farmer} onNavigate={navigate} onVoiceResult={handleVoiceResult} />;
    }
  };

  return (
    <div className="app-shell">
      {/* Header */}
      <header className="app-header">
        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          {screen !== 'home' && (
            <button
              onClick={() => navigate('home')}
              style={{ background: 'none', border: 'none', cursor: 'pointer', color: 'var(--text-secondary)', display: 'flex', padding: 4 }}
              aria-label="Back to home"
              id="back-btn"
            >
              <ArrowLeft size={22} />
            </button>
          )}
          <div className="app-logo">🌾 KrishiPulse</div>
        </div>

        {/* Header Right Actions: Notification Bell + Language selector */}
        <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          <button
            type="button"
            className="bell-btn"
            onClick={() => setIsNotificationOpen(true)}
            aria-label="Open notifications"
            id="bell-btn"
          >
            <Bell size={19} />
            {unreadCount > 0 && <span className="bell-badge">{unreadCount}</span>}
          </button>

          <div className="lang-selector">
            {['en', 'hi', 'mr'].map((l) => (
              <button
                key={l}
                id={`lang-${l}`}
                className={`lang-btn ${lang === l ? 'active' : ''}`}
                onClick={() => changeLang(l)}
              >
                {l === 'en' ? 'EN' : l === 'hi' ? 'हि' : 'म'}
              </button>
            ))}
          </div>
        </div>
      </header>

      {/* Global offline banner */}
      {isOffline && <OfflineBanner cachedAt={null} />}

      {/* Screen content */}
      <main style={{ flex: 1 }}>
        {renderScreen()}
      </main>

      {/* Notification Center Modal Drawer */}
      <NotificationCenter
        isOpen={isNotificationOpen}
        onClose={() => setIsNotificationOpen(false)}
        lang={lang}
      />

      {/* Bottom navigation */}
      <nav className="bottom-nav" aria-label="Main navigation">
        {NAV_ITEMS.map((key) => {
          const def = SCREENS[key];
          const Icon = def.icon;
          const isActive = screen === key;
          return (
            <button
              key={key}
              id={`nav-${key}`}
              className={`nav-item ${isActive ? 'active' : ''}`}
              onClick={() => navigate(key)}
              aria-label={def.label[lang] || def.label.en}
              aria-current={isActive ? 'page' : undefined}
            >
              <Icon size={22} />
              <span className="nav-label">{def.label[lang] || def.label.en}</span>
            </button>
          );
        })}
      </nav>
    </div>
  );
}

