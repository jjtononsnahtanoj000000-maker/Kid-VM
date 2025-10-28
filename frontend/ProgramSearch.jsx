import React, { useState } from 'react';

function ProgramSearch() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);

  const handleSearch = () => {
    // Dummy search logic
    setResults([`${query} found in Internet Archive`, `${query} found in Uptodown`]);
  };

  return (
    <div>
      <h2>Program Search</h2>
      <input placeholder="Search programs..." value={query} onChange={e => setQuery(e.target.value)} />
      <button onClick={handleSearch}>Search</button>
      <ul>
        {results.map((r, i) => <li key={i}>{r}</li>)}
      </ul>
    </div>
  );
}

export default ProgramSearch;