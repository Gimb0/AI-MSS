import React from 'react';
import { Link } from 'react-router-dom';

const Navbar = () => {
    return (
        <nav className="navbar">
            <div className="navbar-brand">AI-MSS</div>
            <div className="navbar-links">
                <Link to="/">Registry</Link>
                <Link to="/inference">Inference</Link>
            </div>
        </nav>
    );
};

export default Navbar;
