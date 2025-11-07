import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [title, setTitle] = useState('');
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);

    const formData = new FormData();
    formData.append('title', title);
    if (file) {
      formData.append('proposal', file);
    } else {
      console.error('No file selected');
      setError('Please select a proposal file');
      setLoading(false);
      return;
    }

    try {
      console.log('Sending request to /analyze with title:', title, 'and file:', file.name);
      const response = await axios.post('/analyze', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      console.log('API Response:', response.data);
      setResult(response.data);
    } catch (err) {
      console.error('API Error:', err.response?.data || err.message);
      setError(err.response?.data?.error || 'Failed to connect to the server');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center p-4">
      <div className="bg-white p-8 rounded-lg shadow-lg w-full max-w-md">
        <h1 className="text-2xl font-bold mb-6 text-center">FYP Market Analysis</h1>
        <form onSubmit={handleSubmit}>
          <div className="mb-4">
            <label className="block text-gray-700 mb-2">Project Title</label>
            <input
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="w-full p-2 border rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            />
          </div>
          <div className="mb-4">
            <label className="block text-gray-700 mb-2">Proposal Document (PDF or Text)</label>
            <input
              type="file"
              accept=".pdf,.txt"
              onChange={(e) => setFile(e.target.files[0])}
              className="w-full p-2 border rounded"
              required
            />
          </div>
          <button
            type="submit"
            className="w-full bg-blue-500 text-white p-2 rounded hover:bg-blue-600 disabled:bg-blue-300"
            disabled={loading}
          >
            {loading ? 'Analyzing...' : 'Analyze'}
          </button>
        </form>
        {result && (
          <div className="mt-6 p-4 bg-green-100 rounded">
            <h2 className="text-lg font-semibold">Result</h2>
            <p><strong>Score:</strong> {result.score}</p>
            <p><strong>Category:</strong> {result.category}</p>
            <p><strong>Details:</strong> {result.details}</p>
            {result.market_insights && (
              <div className="mt-4">
                <h3 className="font-semibold">Market Insights</h3>
                <p className="text-sm text-gray-700">{result.market_insights.notes}</p>
                {result.market_insights.keywords && result.market_insights.keywords.length > 0 ? (
                  <ul className="mt-2 space-y-1 text-sm text-gray-800">
                    {result.market_insights.keywords.map((item) => (
                      <li key={item.keyword} className="border rounded p-2 bg-white">
                        <span className="block font-medium text-gray-900">{item.keyword}</span>
                        <span>Articles found: {item.articles_found}</span>
                        <span className="block">Recency score: {item.recency_score}</span>
                        <span className="block">Keyword bonus: {item.keyword_bonus}</span>
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-sm text-gray-600">No external signals were available.</p>
                )}
              </div>
            )}
          </div>
        )}
        {error && (
          <div className="mt-6 p-4 bg-red-100 rounded">
            <p className="text-red-700"><strong>Error:</strong> {error}</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;