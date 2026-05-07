import React, { useState, useRef } from 'react';
import { apiClient } from '../utils/api';
import './CaptionResult.css';


function CaptionResult({ caption, onSaved }) {
  const [copied, setCopied] = useState(false);
  const [saving, setSaving] = useState(false);
  const canvasRef = useRef(null);

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(caption.generated_text);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch (err) {
      console.error('Failed to copy:', err);
    }
  };

  const handleDownloadImage = async () => {
    const canvas = canvasRef.current;
    const image = caption.image || caption.originalImage;
    
    if (!image) {
      alert('No image to download');
      return;
    }

    try {
      // If image is a file object, convert it to URL
      let imageUrl = image;
      if (image instanceof File) {
        imageUrl = URL.createObjectURL(image);
      } else if (typeof image === 'string' && image.startsWith('http')) {
        // It's already a URL from the server
        imageUrl = image;
      }

      // Create a canvas to draw image + caption
      const img = new Image();
      img.onload = () => {
        canvas.width = img.width;
        canvas.height = img.height + 100;

        const ctx = canvas.getContext('2d');
        ctx.drawImage(img, 0, 0);

        // Add semi-transparent background for text
        ctx.fillStyle = 'rgba(0, 0, 0, 0.7)';
        ctx.fillRect(0, img.height, canvas.width, 100);

        // Add caption text
        ctx.fillStyle = 'white';
        ctx.font = 'bold 20px Arial';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';

        const words = caption.generated_text.split(' ');
        let line = '';
        let y = img.height + 25;

        words.forEach((word) => {
          const testLine = line + word + ' ';
          const metrics = ctx.measureText(testLine);

          if (metrics.width > canvas.width - 40 && line) {
            ctx.fillText(line, canvas.width / 2, y);
            line = word + ' ';
            y += 30;
          } else {
            line = testLine;
          }
        });
        ctx.fillText(line, canvas.width / 2, y);

        // Download
        canvas.toBlob((blob) => {
          const url = URL.createObjectURL(blob);
          const a = document.createElement('a');
          a.href = url;
          a.download = `caption-${Date.now()}.png`;
          document.body.appendChild(a);
          a.click();
          document.body.removeChild(a);
          URL.revokeObjectURL(url);
        });
      };

      if (typeof imageUrl === 'string') {
        img.src = imageUrl;
      }
    } catch (err) {
      console.error('Failed to download:', err);
      alert('Failed to download image');
    }
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const captionData = {
        topic: caption.topic,
        style: caption.style,
        generated_text: caption.generated_text,
      };

      if (caption.originalImage) {
        captionData.image = caption.originalImage;
      }

      await apiClient.saveCaption(captionData);
      alert('Caption saved successfully!');
      onSaved();
    } catch (err) {
      alert('Failed to save caption');
      console.error(err);
    } finally {
      setSaving(false);
    }
  };

  const imageUrl = caption.image ? 
    (typeof caption.image === 'string' ? caption.image : URL.createObjectURL(caption.image)) :
    (caption.originalImage && URL.createObjectURL(caption.originalImage));

  return (
    <div className="caption-result-container">
      <div className="result-box">
        <h3 className="result-title">✨ Generated Caption</h3>
        
        {/* Image Preview */}
        {imageUrl && (
          <div className="image-preview-section">
            <img src={imageUrl} alt="Caption preview" className="result-image" />
          </div>
        )}
        
        <div className="caption-text-container">
          <p className="caption-text">"{caption.generated_text}"</p>
        </div>

        <div className="caption-meta">
          <span className="badge bg-info me-2">📌 {caption.topic || 'Generated'}</span>
          <span className="badge bg-warning text-dark">🎨 {caption.style}</span>
        </div>

        <div className="button-group">
          <button 
            className="btn btn-outline-primary btn-action"
            onClick={handleCopy}
            title="Copy caption to clipboard"
          >
            {copied ? (
              <>✓ Copied!</>
            ) : (
              <>📋 Copy</>
            )}
          </button>

          {imageUrl && (
            <button 
              className="btn btn-outline-info btn-action"
              onClick={handleDownloadImage}
              title="Download image with caption"
            >
              📥 Download
            </button>
          )}
          
          <button 
            className="btn btn-success btn-action"
            onClick={handleSave}
            disabled={saving}
            title="Save caption to history"
          >
            {saving ? (
              <>
                <span className="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
                Saving...
              </>
            ) : (
              '💾 Save'
            )}
          </button>
        </div>
      </div>

      <canvas ref={canvasRef} style={{ display: 'none' }} />
    </div>
  );
}

export default CaptionResult;
