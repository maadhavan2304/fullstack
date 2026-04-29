import React, { useEffect, useState } from "react";

function App() {
  const [doctors, setDoctors] = useState([]);
  const [patients, setPatients] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/doctors")
      .then(res => res.json())
      .then(data => setDoctors(data));

    fetch("http://localhost:8000/patients")
      .then(res => res.json())
      .then(data => setPatients(data));
  }, []);

  const bookAppointment = () => {
    fetch("http://localhost:8000/appointment", {
      method: "POST"
    }).then(() => alert("Appointment Booked"));
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Hospital Dashboard</h1>

      <h2>Doctors</h2>
      <ul>
        {doctors.map(doc => (
          <li key={doc.id}>{doc.name}</li>
        ))}
      </ul>

      <h2>Patients</h2>
      <ul>
        {patients.map(p => (
          <li key={p.id}>{p.name}</li>
        ))}
      </ul>

      <button onClick={bookAppointment}>Book Appointment</button>
    </div>
  );
}

export default App;
