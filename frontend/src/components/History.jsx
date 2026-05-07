import React, { useState, useEffect } from 'react';
import { apiClient } from '../utils/api';
import './History.css';


function History() {
  const [captions, setCaptions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [filterStyle, setFilterStyle] = useState('all');

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await apiClient.getHistory();
      setCaptions(data);
    } catch (err) {
      setError('Failed to load history');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this caption?')) {
      try {
        await apiClient.deleteCaption(id);
        setCaptions(captions.filter(c => c.id !== id));
      } catch (err) {
        alert('Failed to delete caption');
        console.error(err);
      }
    }
  };

  const handleToggleFavorite = async (id) => {
    try {
      const updated = await apiClient.toggleFavorite(id);
      setCaptions(captions.map(c => c.id === id ? updated : c));
    } catch (err) {
      alert('Failed to toggle favorite');
      console.error(err);
    }
  };

  const handleCopy = async (text) => {
    try {
      await navigator.clipboard.writeText(text);
      alert('Copied to clipboard!');
    } catch (err) {
      console.error('Failed to copy:', err);
    }
  };

  const filteredCaptions = filterStyle === 'all' 
    ? captions 
    : captions.filter(c => c.style === filterStyle);

  const styles = [...new Set(captions.map(c => c.style))];

  if (loading) {
    return (
      <div className="history-container">
        <div className="container">
          <div className="text-center py-5">
            <div className="spinner-border text-primary" role="status">
              <span className="visually-hidden">Loading...</span>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="history-container">
        <div className="container">
          <div className="alert alert-danger alert-dismissible fade show" role="alert">
            ⚠️ {error}
            <button type="button" className="btn-close" onClick={() => setError('')}></button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="history-container">
      <div className="container">
        <div className="history-header">
          <h2 className="history-title">📚 Caption History</h2>
          <p className="history-subtitle">Total captions: {captions.length}</p>
        </div>

        {captions.length > 0 && (
          <div className="filter-section">
            <label className="filter-label">Filter by style:</label>
            <div className="filter-buttons">
              <button 
                className={`filter-btn ${filterStyle === 'all' ? 'active' : ''}`}
                onClick={() => setFilterStyle('all')}
              >
                All ({captions.length})
              </button>
              {styles.map(style => (
                <button
                  key={style}
                  className={`filter-btn ${filterStyle === style ? 'active' : ''}`}
                  onClick={() => setFilterStyle(style)}
                >
                  {style} ({captions.filter(c => c.style === style).length})
                </button>
              ))}
            </div>
          </div>
        )}

        {filteredCaptions.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon">📭</div>
            <p className="empty-text">No captions yet. Generate your first caption!</p>
          </div>
        ) : (
          <div className="captions-grid">
            {filteredCaptions.map(caption => (
              <div key={caption.id} className="caption-card">
                {caption.image && (
                  <div className="card-image-container">
                    <img 
                      src={caption.image} 
                      alt={caption.topic} 
                      className="card-image"
                      onError={(e) => e.target.style.display = 'none'}
                    />
                  </div>
                )}

                <div className={`card-content ${caption.is_favorite ? 'favorite' : ''}`}>
                  <div className="card-header">
                    <div className="caption-meta">
                      <span className="badge bg-info">{caption.style}</span>
                      <span className="caption-date">
                        {new Date(caption.created_at).toLocaleDateString()}
                      </span>
                      {caption.is_favorite && <span className="favorite-badge">⭐</span>}
                    </div>
                    <h5 className="card-topic">{caption.topic || 'Generated'}</h5>
                  </div>

                  <div className="card-body">
                    <p className="caption-text">"{caption.generated_text}"</p>
                  </div>

                  <div className="card-footer">
                    <button
                      className={`btn btn-sm btn-action ${caption.is_favorite ? 'favorite-btn' : 'outline-btn'}`}
                      onClick={() => handleToggleFavorite(caption.id)}
                      title={caption.is_favorite ? 'Remove from favorites' : 'Add to favorites'}
                    >
                      {caption.is_favorite ? '⭐ Favorited' : '☆ Favorite'}
                    </button>
                    
                    <button
                      className="btn btn-sm btn-action outline-btn"
                      onClick={() => handleCopy(caption.generated_text)}
                      title="Copy to clipboard"
                    >
                      📋 Copy
                    </button>
                    
                    <button
                      className="btn btn-sm btn-action danger-btn"
                      onClick={() => handleDelete(caption.id)}
                      title="Delete caption"
                    >
                      🗑️ Delete
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default History;
