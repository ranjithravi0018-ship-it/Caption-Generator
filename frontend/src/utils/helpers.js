// Utility functions for the React frontend

export const copyToClipboard = async (text) => {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch (err) {
    console.error('Failed to copy:', err);
    return false;
  }
};

export const formatDate = (dateString) => {
  const options = { year: 'numeric', month: 'short', day: 'numeric' };
  return new Date(dateString).toLocaleDateString(undefined, options);
};

export const formatDateTime = (dateString) => {
  const options = {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  };
  return new Date(dateString).toLocaleDateString(undefined, options);
};

export const truncateText = (text, maxLength = 100) => {
  if (text.length <= maxLength) return text;
  return text.slice(0, maxLength) + '...';
};

export const getStyleEmoji = (style) => {
  const emojiMap = {
    'funny': '😂',
    'aesthetic': '🎨',
    'attitude': '💪',
    'romantic': '💕',
    'sad': '💔',
    'trending': '🔥'
  };
  return emojiMap[style] || '✨';
};

export const showNotification = (message, type = 'info') => {
  // This can be enhanced with a proper notification library
  console.log(`[${type.toUpperCase()}] ${message}`);
};

export const validateTopic = (topic) => {
  if (!topic || typeof topic !== 'string') {
    return { valid: false, error: 'Topic must be a non-empty string' };
  }
  if (topic.length < 2) {
    return { valid: false, error: 'Topic must be at least 2 characters' };
  }
  if (topic.length > 255) {
    return { valid: false, error: 'Topic must not exceed 255 characters' };
  }
  return { valid: true };
};

export const isValidStyle = (style) => {
  const validStyles = ['funny', 'aesthetic', 'attitude', 'romantic', 'sad', 'trending'];
  return validStyles.includes(style);
};
