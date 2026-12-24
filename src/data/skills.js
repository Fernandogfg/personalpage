// `projects` lista os ids (src/data/projects.js) onde a tecnologia foi usada de verdade.
export const skills = {
  frontend: [
    { name: 'React', projects: [1, 2, 3, 7] },
    { name: 'TypeScript', projects: [1, 2, 7] },
    { name: 'JavaScript', projects: [3, 8] },
    { name: 'HTML5 / CSS3', projects: [3, 8] },
    { name: 'Tailwind CSS', projects: [1, 2, 7] },
    { name: 'Framer Motion', projects: [2, 3] },
  ],
  backend: [
    { name: 'Node.js', projects: [1] },
    { name: 'PHP', projects: [1] },
    { name: 'SQL', projects: [1, 2] },
    { name: 'PostgreSQL', projects: [1, 2, 3] },
    { name: 'Supabase', projects: [1, 2, 3] },
    { name: 'Redis', projects: [1] },
    { name: 'Firebase', projects: [7] },
    { name: 'Java', projects: [] },
  ],
  tools: [
    { name: 'Git / GitHub', projects: [1, 2, 3] },
    { name: 'Docker', projects: [1] },
    { name: 'Capacitor (Android)', projects: [1] },
    { name: 'Cloudflare', projects: [1, 2, 3, 8] },
    { name: 'Playwright', projects: [2] },
    { name: 'PWA', projects: [7] },
  ],
};
