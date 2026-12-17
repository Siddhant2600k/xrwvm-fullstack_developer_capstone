
import React, { useState } from 'react';
import './Register.css';

function Register() {
  const [form, setForm] = useState({
    userName: '',
    firstName: '',
    lastName: '',
    email: '',
    password: ''
  });

  const [message, setMessage] = useState('');

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch('/djangoapp/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form)
      });

      const result = await response.json();
      setMessage(result.status);
    } catch {
      setMessage('Registration failed. Please try again.');
    }
  };

  return (
    <div className="container mt-5">
      <div className="card mx-auto p-4" style={{ maxWidth: '500px' }}>
        <h2 className="text-center mb-4">Sign Up</h2>

        <form onSubmit={handleSubmit}>
          <label>Username</label>
          <input className="form-control mb-3" name="userName"
            value={form.userName} onChange={handleChange} required />

          <label>First Name</label>
          <input className="form-control mb-3" name="firstName"
            value={form.firstName} onChange={handleChange} required />

          <label>Last Name</label>
          <input className="form-control mb-3" name="lastName"
            value={form.lastName} onChange={handleChange} required />

          <label>Email</label>
          <input className="form-control mb-3" type="email" name="email"
            value={form.email} onChange={handleChange} required />

          <label>Password</label>
          <input className="form-control mb-3" type="password"
            name="password" value={form.password}
            onChange={handleChange} required />

          <button type="submit" className="btn btn-primary w-100">
            Register
          </button>
        </form>

        {message && <p className="mt-3">{message}</p>}
      </div>
    </div>
  );
}

export default Register;
