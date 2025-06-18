import React from 'react';
import App from './App';

import './TermsConditions.css'; 
import ScrollToTopButton from './ScrollToTopButton';
import { ArrowLeftIcon } from '@heroicons/react/24/outline';



const TermsConditions = () => {
  return (
    <div className="terms-container">
        <a href="/" className="back-link">
        <ArrowLeftIcon className="back-icon" />
        Torna indietro
        </a>
      <h1>Termini e Condizioni d'uso del sito Easy Learning</h1>
      <p className="updated">Data di entrata in vigore: 18 giugno 2025</p>

      <p>
Benvenuto su Easy Learning. I presenti Termini e Condizioni d'Uso ("Termini") regolano l'accesso e l'utilizzo del sito web <a href="https://easylearning.cloud">https://easylearning.cloud</a> ("Sito").
L'utilizzo del Sito comporta l'accettazione integrale dei presenti Termini. Si prega di leggerli attentamente.
      </p>

      <h2>Art. 1 - Definizioni</h2>
      <p>
        <ul>
          <li><strong>Sito:</strong> Il sito web raggiungibile all'indirizzo <a href="https://easylearning.cloud">https://easylearning.cloud</a>.</li>
          <li><strong>Utente:</strong> Qualsiasi persona fisica o giuridica che accede al Sito e utilizza il Servizio.</li>
          <li><strong>Servizio:</strong> La funzionalità offerta dal Sito che permette all'Utente di caricare file digitali ("Contenuti dell'Utente") per essere elaborati e inviati a servizi esterni per specifiche finalità.</li>
          <li><strong>Contenuti dell'Utente:</strong> Qualsiasi file, dato, testo, immagine o altro materiale caricato dall'Utente sul Sito.</li>
          <li><strong>Servizi di Terze Parti:</strong> Piattaforme, software o API esterne e indipendenti dal Titolare, a cui il Sito invia i Contenuti dell'Utente per l'elaborazione.
</li>
        </ul>
      </p>

      <h2>Art. 2 - Oggetto del Servizio</h2>
      <p>
Il Servizio consente all’Utente di caricare contenuti sulla piattaforma gestita dal Titolare. Tali contenuti possono essere trasmessi, in forma automatica o manuale, a servizi di terze parti per l’esecuzione di specifiche funzionalità, come la generazione di testo mediante intelligenza artificiale. In tale contesto, il Titolare opera in qualità di intermediario tecnico tra l’Utente e i servizi esterni integrati nella piattaforma.</p>

      <h2>Art. 3 - Accettazione e Modifiche dei Termini</h2>
      <p>
       L'accesso o l'utilizzo del Servizio costituisce piena accettazione dei presenti Termini. Qualora l'Utente non intenda accettarli, è tenuto ad astenersi dall'utilizzare il Sito e il Servizio.
Il Titolare si riserva il diritto di modificare i presenti Termini in qualsiasi momento. Le modifiche saranno efficaci dalla data di pubblicazione sul Sito. L'Utente verrà informato delle modifiche tramite avviso sul Sito o via email. L'uso continuato del Servizio dopo tali modifiche costituisce accettazione dei nuovi Termini.

 </p>

      <h2>Art. 4 - Funzionamento del Servizio e Ruolo dei Servizi di Terze Parti</h2>
      <p>
L’Utente prende atto e accetta che il funzionamento del Servizio si basa sull’integrazione con un servizio di terze parti, in particolare con la piattaforma Gemini fornita da Google. I Contenuti dell’Utente saranno trasmessi a tale servizio esterno al fine di consentire l’elaborazione automatica tramite intelligenza artificiale.

Il Titolare agisce esclusivamente come intermediario tecnico e non ha alcun controllo sulle modalità operative, sui livelli di sicurezza, sui termini contrattuali o sulle policy sulla privacy applicate da Google relativamente al servizio Gemini.

L’Utente riconosce che il Titolare non potrà essere ritenuto responsabile per eventuali disservizi, violazioni di sicurezza, perdite o danni derivanti dall’utilizzo del servizio Gemini o da eventi ad esso collegati.

Si invita l’Utente a consultare attentamente i termini di servizio e l’informativa sulla privacy di Google relativi a Gemini prima di utilizzare il Servizio.
      </p>

      <h2>Art. 5 - Obblighi e Responsabilità dell'Utente</h2>
      <p>
L'Utente è l'unico ed esclusivo responsabile della natura, della legalità e della titolarità dei Contenuti dell'Utente caricati sul Sito.
L'Utente dichiara e garantisce di disporre di tutti i diritti, le licenze e le autorizzazioni necessarie per caricare e consentire l'elaborazione dei Contenuti dell'Utente come descritto nei presenti Termini.
È severamente vietato caricare Contenuti dell'Utente che siano:
Illegali, diffamatori, osceni, pornografici, minacciosi o che incitino all'odio o alla violenza.
In violazione di diritti di proprietà intellettuale di terzi (es. copyright, marchi).
Contenenti dati personali o sensibili di terzi senza il loro esplicito consenso, in violazione del Regolamento UE 2016/679 (GDPR).
Contenenti virus, malware, trojan o qualsiasi altro codice dannoso.
L'Utente si impegna a manlevare e tenere indenne il Titolare da qualsiasi pretesa, danno, sanzione o spesa (incluse le spese legali) derivante dalla violazione dei presenti Termini e, in particolare, degli obblighi descritti in questo articolo.
      </p>

      <h2>Art. 6 - Proprietà Intellettuale</h2>
      <p>
        <ul>
          <li><strong>Proprietà del Titolare:</strong> Tutti i diritti di proprietà intellettuale relativi al Sito (inclusi testi, grafiche, logo, software e codice) sono di esclusiva proprietà del Titolare.</li>
          <li><strong>Proprietà dei Contenuti dell'Utente:</strong> L'Utente mantiene la piena ed esclusiva proprietà dei Contenuti dell'Utente caricati.</li>
          <li><strong>Licenza d'Uso:</strong> Caricando i Contenuti dell'Utente, l'Utente concede al Titolare una licenza non esclusiva, trasferibile, sub-licenziabile, gratuita e mondiale, strettamente limitata allo scopo di fornire, mantenere, proteggere e migliorare il Servizio. Questa licenza include esplicitamente il diritto per il Titolare di trasmettere i Contenuti dell'Utente ai Servizi di Terze Parti necessari per l'erogazione del Servizio stesso. Tale licenza cesserà una volta che i Contenuti dell'Utente verranno eliminati dai nostri sistemi.</li>
        </ul>
    </p>

      <h2>Art. 7 - Limitazione di Responsabilità</h2>
      <p>
Il Servizio è fornito "così com'è" ("as is") e "come disponibile" ("as available"), senza alcuna garanzia, esplicita o implicita, di funzionamento continuo, assenza di errori o idoneità a scopi specifici.
Nei limiti massimi consentiti dalla legge, il Titolare non sarà responsabile per danni diretti, indiretti, incidentali o consequenziali (inclusa la perdita di dati, profitti o opportunità di business) derivanti dall'uso o dall'impossibilità di usare il Servizio.
In particolare, il Titolare non è responsabile per:
Qualsiasi azione, omissione o policy dei Servizi di Terze Parti.
La perdita, corruzione o cancellazione dei Contenuti dell'Utente.
Interruzioni del Servizio dovute a cause di forza maggiore o a eventi fuori dal ragionevole controllo del Titolare.
Le limitazioni di cui sopra non si applicano in caso di dolo o colpa grave del Titolare e non pregiudicano i diritti inderogabili garantiti ai consumatori dal Codice del Consumo (D.Lgs. 206/2005).
      </p>

 <h2>Art. 8 - Privacy Policy</h2>
<p>Il trattamento dei dati personali dell'Utente è disciplinato dalla nostra Privacy Policy, redatta in conformità al Regolamento UE 2016/679 (GDPR). La Privacy Policy è da considerarsi parte integrante e sostanziale dei presenti Termini ed è consultabile al seguente link: <a href="/privacypolicy" >Privacy policy</a>.
</p>
<h2>Art. 9 - Sospensione e Interruzione del Servizio</h2>
<p>Il Titolare si riserva il diritto di sospendere o terminare l'accesso al Servizio a qualsiasi Utente, con o senza preavviso, in caso di violazione dei presenti Termini, di normative di legge o su richiesta delle autorità competenti.
</p>
<h2>Art. 10 - Legge Applicabile e Foro Competente</h2>
<p>I presenti Termini sono regolati dalla legge italiana.
Per qualsiasi controversia derivante dall'interpretazione o esecuzione dei presenti Termini:

Se l'Utente è un "Consumatore" (persona fisica che agisce per scopi estranei all'attività imprenditoriale, commerciale, artigianale o professionale), il foro competente sarà inderogabilmente quello del luogo di residenza o domicilio del Consumatore.
In tutti gli altri casi (utenti professionali), il foro competente in via esclusiva sarà quello di Roma, Italia.
</p>
<h2>Art. 11 - Contatti</h2>
<p>Per qualsiasi domanda o comunicazione relativa ai presenti Termini, è possibile contattare il Titolare all'indirizzo email: <a href="mailto:info@easylearning.cloud">info@easylearning.cloud</a>
      </p>
            <ScrollToTopButton />

    </div>
  );
};

export default TermsConditions;
