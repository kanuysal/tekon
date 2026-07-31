import { dev } from 'astro';

dev({
  root: '.',
  server: {
    port: 5321,
    host: true
  }
}).catch(err => {
  console.error("Failed to start dev server:", err);
});
