// src/components/Navbar.jsx
import React from 'react';
import { Link } from 'react-router-dom';

const navbarStyle = {
  backgroundColor: '#333',
  padding: '1rem',
  display: 'flex',
  justifyContent: 'space-between',
  alignItems: 'center',
};

const linkStyle = {
  color: 'white',
  textDecoration: 'none',
  margin: '0 1rem',
  fontSize: '1.1rem',
};

const Navbar = () => {
  return (
    <nav style={navbarStyle}>
      <div>
        <Link to="/" style={linkStyle}>ISL Translator</Link>
      </div>
      <div>
        <Link to="/translate" style={linkStyle}>Translate</Link>
        <Link to="/login" style={linkStyle}>Login</Link>
        <Link to="/signup" style={linkStyle}>Signup</Link>
      </div>
    </nav>
  );
};

export default Navbar;