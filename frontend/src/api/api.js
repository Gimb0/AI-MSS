import axios from 'axios';

const API_URL = 'http://127.0.0.1:8000';

export const api = axios.create({
    baseURL: API_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export const getModels = async () => {
    const response = await api.get('/models');
    return response.data;
};

export const addModel = async (modelData) => {
    const response = await api.post('/models', modelData);
    return response.data;
};
