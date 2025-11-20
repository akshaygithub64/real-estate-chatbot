import React, { useState } from 'react';
function QueryInput({ onSubmit }) {
  const [query, setQuery] = useState('');
  const [useLLM, setUseLLM] = useState(false);
  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(query, useLLM);
  };
  return (
    <form onSubmit={handleSubmit} className="mb-4">
      <div className="input-group">
        <input
          type="text"
          className="form-control"
          placeholder="Enter query (e.g., Analyze Wakad)"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
        <button className="btn btn-primary" type="submit">Analyze</button>
      </div>
      <div className="form-check mt-2">
        <input
          className="form-check-input"
          type="checkbox"
          checked={useLLM}
          onChange={(e) => setUseLLM(e.target.checked)}
        />
        <label className="form-check-label">Use LLM for summary</label>
      </div>
    </form>
  );
}
export default QueryInput;