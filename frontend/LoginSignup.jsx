import React, { useState } from 'react';

function LoginSignup() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [loggedIn, setLoggedIn] = useState(false);

  const handleLogin = () => {
    // Placeholder: Assume login always succeeds
    setLoggedIn(true);
  };

  return (
    <div>
      <h2>Login/Signup</h2>
      {!loggedIn ? (
        <>
          <input placeholder="Username" value={username} onChange={e => setUsername(e.target.value)} />
          <input placeholder="Password" type="password" value={password} onChange={e => setPassword(e.target.value)} />
          <button onClick={handleLogin}>Login</button>
        </>
      ) : (
        <p>Welcome, {username}!</p>
      )}
    </div>
  );
}

export default LoginSignup;