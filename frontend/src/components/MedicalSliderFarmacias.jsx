import React from "react";
import "../css/medicalCarousel.css";

const medicalPartners = [
  { name: "Fybeca", logo: "/images/medicalnetwork/Fybeca.jpg" },
  { name: "Sana Sana", logo: "/images/medicalnetwork/SANA-SANA.webp" },
  { name: "Pharmacy's", logo: "/images/medicalnetwork/Pharmacys.png" },
  { name: "Cruz Azul", logo: "/images/medicalnetwork/Cruz azul.png" },
  { name: "Medicity", logo: "/images/medicalnetwork/Medicity.png" },
  { name: "Economicas", logo: "/images/medicalnetwork/Economicas.png" },
  { name: "Intelmed", logo: "/images/medicalnetwork/Intelmed.png" },
  { name: "Vanttive", logo: "/images/medicalnetwork/Vanttive.png" },

];

export default function MedicalSliderFarmacias() {
  return (
    <section className="py-10 px-0">
      <div className="mb-6">
        <h2 className="inline-block text-white text-2xl font-bold py-4 px-6 rounded-r-full" style={{backgroundColor: 'rgb(240 133 11)'}}>
          Quienes nos acompañan en esta trayectoria
        </h2>
      </div>

      <div className="carousel-wrapper">
        <div className="carousel-track">
          {[...medicalPartners, ...medicalPartners].map((partner, index) => (
            <div key={index} className="carousel-slide">
              <img src={partner.logo} alt={partner.name} className="w-32 h-32 object-contain mb-2" />
              <p className="text-gray-700 text-center font-medium">{partner.name}</p>
            </div>
          ))}
        </div>
      </div>

      <div className="flex justify-center mt-6">
        <a href="/planes" className="btn-secondary">Tu cobertura ideal está a un clic</a>
      </div>
    </section>
  );
}