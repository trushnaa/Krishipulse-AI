import React, { StrictMode, Component } from 'react';
import { createRoot } from 'react-dom/client';
import './index.css';
import App from './App.jsx';

class ErrorBoundary extends Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error) {
    return { hasError: true, error };
  }

  componentDidCatch(error, errorInfo) {
    console.error('[KRISHIPULSE APP ERROR]:', error, errorInfo);
  }

  handleReset = () => {
    try {
      localStorage.clear();
    } catch {}
    window.location.reload();
  };

  render() {
    if (this.state.hasError) {
      return (
        <div style={{
          minHeight: '100vh',
          backgroundColor: '#FAF7F2',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
          padding: '24px',
          textAlign: 'center',
          fontFamily: "'Outfit', sans-serif"
        }}>
          <div style={{
            fontSize: '48px',
            marginBottom: '16px'
          }}>🌾</div>
          <h2 style={{
            fontSize: '20px',
            fontWeight: '800',
            color: '#1C1917',
            marginBottom: '8px'
          }}>KrishiPulse Application Error</h2>
          <p style={{
            fontSize: '13px',
            color: '#57534E',
            marginBottom: '20px',
            maxWidth: '320px',
            lineHeight: '1.5'
          }}>
            {this.state.error?.message || 'An unexpected rendering error occurred in the application.'}
          </p>
          <button
            onClick={this.handleReset}
            style={{
              padding: '12px 24px',
              backgroundColor: '#166534',
              color: '#FFFFFF',
              border: 'none',
              borderRadius: '16px',
              fontWeight: '700',
              fontSize: '14px',
              cursor: 'pointer',
              boxShadow: '0 4px 12px rgba(22, 101, 52, 0.2)'
            }}
          >
            Reset Session & Reload
          </button>
        </div>
      );
    }

    return this.props.children;
  }
}

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <ErrorBoundary>
      <App />
    </ErrorBoundary>
  </StrictMode>,
);
