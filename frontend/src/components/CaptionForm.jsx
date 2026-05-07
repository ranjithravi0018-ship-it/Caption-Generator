import React, { useState, useRef } from 'react';
import CaptionResult from './CaptionResult';
import { apiClient } from '../utils/api';
import './CaptionForm.css';


function CaptionForm({ onCaptionSaved }) {
  const [topic, setTopic] = useState('');
  const [style, setStyle] = useState('funny');
  const [loading, setLoading] = useState(false);
  const [generatedCaption, setGeneratedCaption] = useState(null);
  const [error, setError] = useState('');
  const [selectedImage, setSelectedImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const fileInputRef = useRef(null);

  const handleImageSelect = (e) => {
    const file = e.target.files[0];
    if (file) {
      // Validate file type
      if (!file.type.startsWith('image/')) {
        setError('Please select a valid image file');
        return;
      }
      
      // Validate file size (5MB max)
      if (file.size > 5 * 1024 * 1024) {
        setError('Image size must be less than 5MB');
        return;
      }

      setSelectedImage(file);
      
      // Create preview
      const reader = new FileReader();
      reader.onloadend = () => {
        setImagePreview(reader.result);
      };
      reader.readAsDataURL(file);
      setError('');
    }
  };

  const handleRemoveImage = () => {
    setSelectedImage(null);
    setImagePreview(null);
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const handleGenerate = async (e) => {
    e.preventDefault();
    
    if (!topic.trim() && !selectedImage) {
      setError('Please enter a topic or upload an image');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const caption = await apiClient.generateCaption(topic, style, selectedImage);
      setGeneratedCaption({ ...caption, originalImage: selectedImage });
    } catch (err) {
      setError('Failed to generate caption. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleCaptionSaved = () => {
    onCaptionSaved();
    setGeneratedCaption(null);
    setTopic('');
    setSelectedImage(null);
    setImagePreview(null);
  };

  return (
    <div className="caption-form-container">
      <div className="container">
        <div className="row">
          <div className="col-lg-8 mx-auto">
            <form onSubmit={handleGenerate} className="caption-form">
              <h2 className="form-title">✨ Generate Your Caption</h2>
              
              {/* Image Upload Section */}
              <div className="image-upload-section mb-4">
                <label className="form-label fw-bold">Upload Photo (Optional)</label>
                <div className="image-upload-area">
                  {imagePreview ? (
                    <div className="image-preview-container">
                      <img src={imagePreview} alt="Preview" className="image-preview" />
                      <button 
                        type="button"
                        className="btn btn-sm btn-danger remove-image-btn"
                        onClick={handleRemoveImage}
                      >
                        ✕ Remove Image
                      </button>
                    </div>
                  ) : (
                    <div 
                      className="upload-placeholder"
                      onClick={() => fileInputRef.current?.click()}
                    >
                      <div className="upload-icon">📸</div>
                      <p>Click to upload your photo</p>
                      <small>or drag and drop</small>
                    </div>
                  )}
                  <input
                    ref={fileInputRef}
                    type="file"
                    accept="image/*"
                    onChange={handleImageSelect}
                    className="d-none"
                    id="image-input"
                  />
                </div>
              </div>
              
              <div className="mb-3">
                <label htmlFor="topic" className="form-label fw-bold">
                  Topic (Optional if Image Uploaded)
                </label>
                <input
                  type="text"
                  className="form-control form-control-lg"
                  id="topic"
                  placeholder="Enter a topic for your caption..."
                  value={topic}
                  onChange={(e) => setTopic(e.target.value)}
                  disabled={loading}
                />
              </div>

              <div className="mb-3">
                <label htmlFor="style" className="form-label fw-bold">
                  Caption Style
                </label>
                <select
                  className="form-select form-select-lg"
                  id="style"
                  value={style}
                  onChange={(e) => setStyle(e.target.value)}
                  disabled={loading}
                >
                  <optgroup label="Popular Styles">
                    <option value="funny">😂 Funny - Make them laugh</option>
                    <option value="aesthetic">🎨 Aesthetic - Soft & beautiful</option>
                    <option value="attitude">💪 Attitude - Confident & bold</option>
                    <option value="trending">🔥 Trending - What's hot now</option>
                  </optgroup>
                  <optgroup label="Emotional">
                    <option value="romantic">💕 Romantic - Love & affection</option>
                    <option value="sad">💔 Sad - Deep feelings</option>
                    <option value="inspirational">✨ Inspirational - Motivate & inspire</option>
                  </optgroup>
                  <optgroup label="Unique Styles">
                    <option value="casual">😌 Casual - Relaxed & chill</option>
                    <option value="professional">💼 Professional - Business ready</option>
                    <option value="poetic">📝 Poetic - Artistic & lyrical</option>
                    <option value="minimalist">🤍 Minimalist - Simple & clean</option>
                    <option value="dark_humor">🖤 Dark Humor - Witty & sarcastic</option>
                  </optgroup>
                </select>
              </div>

              {error && (
                <div className="alert alert-danger alert-dismissible fade show" role="alert">
                  ⚠️ {error}
                  <button type="button" className="btn-close" onClick={() => setError('')}></button>
                </div>
              )}

              <button 
                type="submit" 
                className="btn btn-primary btn-lg w-100 fw-bold"
                disabled={loading}
              >
                {loading ? (
                  <>
                    <span className="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
                    Generating...
                  </>
                ) : (
                  '✨ Generate Caption'
                )}
              </button>
            </form>

            {generatedCaption && (
              <CaptionResult 
                caption={generatedCaption} 
                onSaved={handleCaptionSaved}
              />
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default CaptionForm;
