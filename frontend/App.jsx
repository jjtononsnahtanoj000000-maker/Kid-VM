import React from 'react';
import VMControl from './VMControl';
import LoginSignup from './LoginSignup';
import ProgramSearch from './ProgramSearch';

function App() {
  return (
    <div>
      <h1>Kid VM</h1>
      <LoginSignup />
      <VMControl />
      <ProgramSearch />
    </div>
  );
}

export default App;