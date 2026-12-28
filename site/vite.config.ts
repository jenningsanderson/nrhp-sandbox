import { defineConfig } from 'vite';
export default defineConfig({ base: './', build: { outDir: 'dist', target: 'es2022',
  rollupOptions: { output: { manualChunks: {
    maplibre: ['maplibre-gl'], three: ['three'], parquet: ['hyparquet', 'hyparquet-compressors'] } } } } });
