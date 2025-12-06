// frontend/src/components/CreateClientForm.js
import React, { useState } from "react";

const CreateClientForm = ({ createClient }) => {
    const [name, setName] = useState("");
    const [email, setEmail] = useState("");
    const [phone, setPhone] = useState("");

    const handleSubmit = (e) => {
        e.preventDefault();
        const newClient = { name, email, phone };
        createClient(newClient);
        setName("");
        setEmail("");
        setPhone("");
    };

    return (
        <div>
            <h2>Crear Nuevo Cliente</h2>
            <form onSubmit={handleSubmit}>
                <label>Nombre:</label>
                <input
                    type="text"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    required
                />
                <br />
                <label>Email:</label>
                <input
                    type="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    required
                />
                <br />
                <label>Teléfono:</label>
                <input
                    type="text"
                    value={phone}
                    onChange={(e) => setPhone(e.target.value)}
                    required
                />
                <br />
                <button type="submit">Crear Cliente</button>
            </form>
        </div>
    );
};

export default CreateClientForm;
