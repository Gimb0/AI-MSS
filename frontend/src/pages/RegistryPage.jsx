import React, { useEffect, useState } from 'react';
import { getModels, addModel } from '../api/api';

const RegistryPage = () => {
    const [models, setModels] = useState([]);
    const [newModel, setNewModel] = useState({ name: '', path: '', description: '', type: 'onnx', active: true });
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    const fetchModels = async () => {
        try {
            const data = await getModels();
            setModels(data.filter(m => m.active)); // Client-side filtering as per requirement
        } catch (err) {
            setError('Failed to fetch models');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchModels();
    }, []);

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await addModel(newModel);
            setNewModel({ name: '', path: '', description: '', type: 'onnx', active: true });
            fetchModels(); // Refresh list
        } catch (err) {
            alert('Failed to add model: ' + err.response?.data?.detail || err.message);
        }
    };

    if (loading) return <div>Loading...</div>;
    if (error) return <div>{error}</div>;

    return (
        <div className="page-container">
            <h1>Model Registry</h1>

            <div className="collection-grid">
                {models.length === 0 ? (
                    <div className="no-models-message" style={{ gridColumn: '1 / -1', textAlign: 'center', padding: '2rem', color: 'var(--text-secondary)' }}>
                        <p>No active models found. Add one below!</p>
                    </div>
                ) : (
                    models.map(model => (
                        <div key={model.id} className="model-card">
                            <h3>{model.name}</h3>
                            <p><strong>Type:</strong> {model.type}</p>
                            <p>{model.description}</p>
                            <p className="path-text">{model.path}</p>
                        </div>
                    ))
                )}
            </div>

            <div className="form-container">
                <h2>Add New Model</h2>
                <form onSubmit={handleSubmit}>
                    <div className="form-group">
                        <label>Name</label>
                        <input
                            type="text"
                            value={newModel.name}
                            onChange={e => setNewModel({ ...newModel, name: e.target.value })}
                            required
                        />
                    </div>
                    <div className="form-group">
                        <label>Path</label>
                        <input
                            type="text"
                            value={newModel.path}
                            onChange={e => setNewModel({ ...newModel, path: e.target.value })}
                            required
                        />
                    </div>
                    <div className="form-group">
                        <label>Type</label>
                        <select
                            value={newModel.type}
                            onChange={e => setNewModel({ ...newModel, type: e.target.value })}
                        >
                            <option value="onnx">ONNX</option>
                            <option value="pytorch">PyTorch</option>
                            <option value="tensorflow">TensorFlow</option>
                        </select>
                    </div>
                    <div className="form-group">
                        <label>Description</label>
                        <textarea
                            value={newModel.description}
                            onChange={e => setNewModel({ ...newModel, description: e.target.value })}
                        />
                    </div>
                    <button type="submit" className="btn-primary">Add Model</button>
                </form>
            </div>
        </div>
    );
};

export default RegistryPage;
