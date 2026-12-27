// All wording, names and image paths live here. Everything is sample content, written for this build.
const img = (n) => `/images/${n}.jpg`;

export const site = {
  name: 'CASA INTERIOR',
  email: 'hello@example.com',
  formEndpoint: '', // add a form service URL to receive enquiries
  address: ['12 Sample Street', 'Your City'],
  hours: 'Weekdays, 10:00 to 17:00',
  social: [
    { label: 'Instagram', href: 'https://www.instagram.com/' },
    { label: 'Pinterest', href: 'https://www.pinterest.com/' },
    { label: 'Behance', href: 'https://www.behance.net/' },
  ],
  nav: [
    { label: 'Studio', to: '/#studio' },
    { label: 'Projects', to: '/projects' },
    { label: 'Philosophy', to: '/#philosophy' },
    { label: 'Expertise', to: '/#expertise' },
    { label: 'Contact', to: '/contact' },
  ],
};

export const projects = [
  {
    slug: 'harbour-house', title: 'Harbour House', category: 'Family home', location: 'Bergen', year: '2025',
    scope: 'Layout · Mineral paint · Cabinetry', cta: 'Visit Harbour House',
    text: 'A sea-facing home regrouped around one deep red wall, with every room borrowing light from the next.',
    cover: img('still-living'), second: img('still-kitchen'),
    gallery: ['still-living', 'still-kitchen', 'still-dining', 'still-bath', 'still-bedroom'].map(img),
  },
  {
    slug: 'casa-oliva', title: 'Casa Oliva', category: 'Country house', location: 'Menorca', year: '2025',
    scope: 'Architecture · Clay plaster · Shading', cta: 'Visit Casa Oliva',
    text: 'Thick olive walls, tall arches and a pale curved sofa keep this farmhouse cool through the afternoon.',
    cover: img('forma-living'), tall: img('forma-tall'), second: img('forma-kitchen'),
    gallery: ['forma-living', 'forma-kitchen', 'forma-dining', 'forma-bath', 'forma-hall'].map(img),
  },
  {
    slug: 'the-copper-room', title: 'The Copper Room', category: 'Bar and dining', location: 'Porto', year: '2024',
    scope: 'Bar joinery · Seating · Lighting', cta: 'Visit The Copper Room',
    text: 'A late-opening bar where the bottles do the lighting and the banquettes swallow the noise.',
    cover: img('line-bar'), tall: img('line-tall'), second: img('line-dining'),
    gallery: ['line-bar', 'line-dining', 'line-lounge', 'line-hall'].map(img),
  },
  {
    slug: 'maison-verre', title: 'Maison Verre', category: 'Apartment', location: 'Lyon', year: '2024',
    scope: 'Restoration · Textiles · Sound', cta: 'Visit Maison Verre',
    text: 'An old apartment given back its long hallway, then softened with moss velvet and a wine-red rug.',
    cover: img('sable-living'), second: img('sable-hall'),
    gallery: ['sable-living', 'sable-hall', 'sable-bedroom', 'atrium'].map(img),
  },
  {
    slug: 'villa-serra', title: 'Villa Serra', category: 'Hillside villa', location: 'Lake Garda', year: '2026',
    scope: 'Renovation · Stonework · Lighting', cta: 'Visit Villa Serra',
    text: 'A hillside villa opened to the water on one side and kept dark, quiet and cool on the other.',
    cover: img('featured'), second: img('ombra-bath'),
    gallery: ['featured', 'ombra-bath', 'ombra-bedroom', 'ombra-kitchen', 'terrace'].map(img),
  },
];

export const home = {
  hero: { image: img('hero'), text: 'A small design studio making rooms out of colour, stone and low light, one careful decision at a time.', cta: 'See the projects' },
  studio: {
    label: 'THE STUDIO*',
    title: 'A good room changes the pace of your day. We design for that moment you slow down and stay.',
    text: 'Every commission starts with how you live, not with how a room should look. We sketch, test materials in your own light and edit until the plan feels obvious, so the finished space is easy to live in and hard to leave.',
  },
  work: { label: 'RECENT WORK*', title: 'Rooms that hold their own.', text: 'Four sample projects, from a family home to a bar that opens late.' },
  featured: { label: 'IN FOCUS*', title: ['Built around', 'the dusk.'], text: 'A hillside villa planned for the last hour of daylight.', cta: 'Open the project', slug: 'villa-serra' },
  expertise: {
    label: 'WHAT WE DO*', title: ['Big gestures.', 'Small tolerances.'], text: 'We take a project from first floor plan to final cushion, or step in for the part you need most.',
    photo: img('view-room'), photoText: 'Rooms with a point of view.',
    cards: [
      { title: 'Interior Architecture.', image: img('atrium'), items: ['Floor plans and flow', 'Finishes and surfaces', 'Construction drawings', 'Built-in details'] },
      { title: 'Homes.', image: img('sable-hall'), items: ['Houses and apartments', 'Furniture and lamps', 'Made-to-measure cabinetry', 'Art and objects'] },
      { title: 'Art Direction.', image: img('study-samples'), items: ['Ideas and references', 'Image making', 'Colour and texture studies', 'A look for your brand'] },
    ],
  },
  process: {
    label: 'HOW IT WORKS*', title: ['Three steps', 'to the front door.'], text: 'You always know what happens next, who is doing it and what it costs.', cta: 'Begin a project',
    steps: [
      { title: 'Listen', icon: 'eye', image: img('study-wide'), text: 'We walk through the space together and learn how you want to use it.' },
      { title: 'Draw & Test', icon: 'layers', image: img('study-desk'), text: 'Plans, models and real samples turn the first ideas into one clear design.' },
      { title: 'Build & Style', icon: 'home', image: img('study-samples'), text: 'We stay on site with the makers until the last lamp is switched on.', list: ['Final drawings', 'Site visits', 'Styling day'] },
    ],
  },
  words: {
    label: 'IN THEIR WORDS*', title: ['Rooms go quiet.', 'Clients don’t.'], text: 'Sample quotes that show how this section works. Replace them with words from your own clients.',
    quotes: [
      { name: 'Client One', project: 'Harbour House', image: img('portrait-1'), quote: '“Sample quote. We used to pass through the living room. Now it is where every evening ends up.”' },
      { name: 'Client Two', project: 'Casa Oliva', image: img('portrait-2'), quote: '“Sample quote. The house stays cool, the light stays soft and nobody wants to go home.”' },
      { name: 'Client Three', project: 'The Copper Room', image: img('portrait-3'), quote: '“Sample quote. Regulars ask who designed the bar before they ask what is on the menu.”' },
      { name: 'Client Four', project: 'Maison Verre', image: img('portrait-4'), quote: '“Sample quote. They found a hallway we had forgotten and made it the best room we own.”' },
    ],
  },
  philosophy: {
    label: 'WHAT WE BELIEVE*', title: 'Edit, then edit again.', text: 'We keep taking things away until the room starts to speak. What is left gets all of our attention.',
    items: [
      { title: 'Real materials', image: img('mat-stone'), text: 'Stone, timber and plaster that pick up marks and look better for it.' },
      { title: 'Light before furniture', image: img('mat-light'), text: 'We plan where the sun lands first and place everything else around it.' },
      { title: 'Made for people', image: img('mat-human'), text: 'If you hesitate before sitting down, we have done it wrong.' },
    ],
  },
  cta: { label: 'YOUR TURN*', title: 'Shall we make a room together?', text: 'Send us a floor plan, a photo or just a rough idea.', button: 'Get in touch', image: img('atrium') },
};

export const contact = {
  label: 'ENQUIRIES', title: 'Tell us about your place.', text: 'A few lines are enough to begin. We will come back with questions and a time to talk.',
  image: img('studio-contact'), statement: ['Good rooms start', 'with good questions.'], note: 'Interiors and architecture', reply: 'We answer every message',
};

export const footer = { label: 'SAY HELLO*', title: ['Got a room in mind?', 'We’d love to see it.'], line: 'INTERIOR DESIGN STUDIO', end: 'SAMPLE CONTENT' };
