import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Main from './pages/Main';
import NotFound from './pages/NotFound';
import Contact from './pages/Contact';
import TutorialPage from './pages/TutorialPage';
import EmployeeTutorialPage from './pages/EmployeeTutorialPage';

import MedicalNetworks from './pages/MedicalNetworks';
import MedicalFarmacias from './pages/MedicalFarmacias';
import QuotePage from './pages/QuotePage';
import AboutPage from './pages/About';
import PlansPage from './pages/Plans'; 
import FormsPage from './pages/FormsPage'; 


function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Main />} />
        <Route path="/contact" element={<Contact />} />
        <Route path="/medical-networks" element={<MedicalNetworks />} />
        <Route path="/medical-farmacias" element={<MedicalFarmacias />} />
        <Route path="/quote" element={<QuotePage />} />
        <Route path="/planes" element={<PlansPage/>} />
        <Route path="/formularios" element={<FormsPage />} />
        <Route path="/nosotros" element={<AboutPage />} />
        <Route path="/tutoriales" element={<TutorialPage />} />
        <Route path="/tutoriales/empleados" element={<EmployeeTutorialPage />} />


        {/* Página 404 como fallback */}
        <Route path="*" element={<NotFound />} />
      </Routes>
    </Router>
  );
}

export default App;
