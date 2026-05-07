const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const apiClient = {
  generateCaption: async (topic, style, imageFile = null) => {
    const formData = new FormData();
    formData.append('topic', topic);
    formData.append('style', style);
    if (imageFile) {
      formData.append('image', imageFile);
    }

    const response = await fetch(`${API_BASE_URL}/generate/`, {
      method: 'POST',
      body: formData,
    });
    if (!response.ok) {
      throw new Error('Failed to generate caption');
    }
    return response.json();
  },

  saveCaption: async (caption) => {
    const formData = new FormData();
    formData.append('topic', caption.topic);
    formData.append('style', caption.style);
    formData.append('generated_text', caption.generated_text);
    if (caption.image) {
      formData.append('image', caption.image);
    }

    const response = await fetch(`${API_BASE_URL}/save/`, {
      method: 'POST',
      body: formData,
    });
    if (!response.ok) {
      throw new Error('Failed to save caption');
    }
    return response.json();
  },

  getHistory: async () => {
    const response = await fetch(`${API_BASE_URL}/history/`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    if (!response.ok) {
      throw new Error('Failed to fetch history');
    }
    return response.json();
  },

  deleteCaption: async (id) => {
    const response = await fetch(`${API_BASE_URL}/delete/${id}/`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    if (!response.ok) {
      throw new Error('Failed to delete caption');
    }
    return response.json();
  },

  toggleFavorite: async (id) => {
    const response = await fetch(`${API_BASE_URL}/favorite/${id}/`, {
      method: 'PATCH',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    if (!response.ok) {
      throw new Error('Failed to toggle favorite');
    }
    return response.json();
  },
};
