// frontend/src/App.js
import React, { useState, useEffect } from "react";
import axios from "axios";
import ClientList from "./components/ClientList";
import CreateClientForm from "./components/CreateClientForm";

function App() {
    const [clients, setClients] = useState([]);

    useEffect(() => {
        // Obtener la lista de clientes al cargar la página
        axios.get("http://127.0.0.1:8000/clients/")
            .then(response => setClients(response.data))
            .catch(error => console.error("Error al cargar los clientes:", error));
    }, []);

    // Función para crear un cliente
    const createClient = (client) => {
        axios.post("http://127.0.0.1:8000/clients/", client)
            .then(response => {
                setClients([...clients, response.data]);
            })
            .catch(error => console.error("Error al crear el cliente:", error));
    };

    return (
        <div className="App">
            <h1>Gestión de Clientes</h1>
            <CreateClientForm createClient={createClient} />
            <ClientList clients={clients} />
        </div>
    );
}

export default App;
