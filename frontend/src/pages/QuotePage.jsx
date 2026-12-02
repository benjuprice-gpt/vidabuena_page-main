import React from "react";
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';

export default function QuotePage() {
  return (
    <>
      <Navbar />
      <section
        className="bg-cover bg-center px-4 py-32 md:py-32"
        style={{ backgroundImage: `url(/images/bg_landing.png)` }}
      >
        <div className="text-center max-w-2xl mx-auto mb-10 md:mb-16 px-4">
          <h1 className="text-2xl sm:text-3xl md:text-4xl font-bold mb-4 leading-snug" style={{color: 'rgb(240 133 11)'}}>
            Tu plan ideal empieza aquí
          </h1>
          <p className="text-gray-600 text-base sm:text-lg mb-6">
            Cotízalo en minutos. Nosotros nos encargamos del resto.
          </p>
          <a
            href="#cotizacion"
            className="inline-block text-white font-semibold px-6 py-3 rounded-full shadow-md transition duration-300 ease-in-out hover:opacity-90" style={{backgroundColor: 'rgb(240 133 11)'}}
          >
            Solicita tu cotización
          </a>
        </div>

        <div className="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-10 items-start px-2 sm:px-6">
          <div className="flex justify-center">
            <img
              src="/images/family.jpeg"
              alt="Familia feliz"
              className="w-full max-w-[320px] sm:max-w-md rounded-lg shadow-md object-cover"
            />
          </div>

          <div
            id="cotizacion"
            className="rounded-xl shadow-xl w-full max-w-md mx-auto overflow-hidden"
            style={{ height: '853px', backgroundColor: 'white' }}
          >
            <iframe
              src="https://api.leadconnectorhq.com/widget/form/Bv59gXPKZyCIKzU0BUEP"
              style={{ width: '100%', height: '100%', border: 'none', borderRadius: '8px' }}
              id="inline-Bv59gXPKZyCIKzU0BUEP"
              data-layout="{'id':'INLINE'}"
              data-trigger-type="alwaysShow"
              data-trigger-value=""
              data-activation-type="alwaysActivated"
              data-activation-value=""
              data-deactivation-type="neverDeactivate"
              data-deactivation-value=""
              data-form-name="Cotización Web"
              data-height="853"
              data-layout-iframe-id="inline-Bv59gXPKZyCIKzU0BUEP"
              data-form-id="Bv59gXPKZyCIKzU0BUEP"
              data-cookie-consent="true"
              data-cookie-consent-provider="auto"
              title="Cotización Web"
            />
          </div>
        </div>
      </section>
      <Footer />
    </>
  );
}
