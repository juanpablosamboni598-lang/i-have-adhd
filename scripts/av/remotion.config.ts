// Plantilla de remotion.config.ts para Shorts/Reels: cópiala a la raíz del proyecto Remotion.
// Composición: width 1080, height 1920, fps 60.
// Flujo de máxima calidad: Remotion exporta intermedio ProRes HQ y luego
//   scripts/av/render_shorts.sh out/intermedio.mov out/final.mp4   (H.264 + -14 LUFS)
// Licencia Remotion: gratis para personas y empresas de hasta 3 empleados; si no, licencia de pago.
import {Config} from '@remotion/cli/config';

Config.setVideoImageFormat('png');        // fotogramas sin pérdida (jpeg mete artefactos en ilustraciones)
Config.setCodec('prores');                // intermedio sin pérdida visible
Config.setProResProfile('hq');
Config.setColorSpace('bt709');
Config.setConcurrency(null);              // usa todos los núcleos
Config.setOverwriteOutput(true);
// Si prefieres exportar directo desde Remotion (un solo paso), cambia a:
// Config.setCodec('h264'); Config.setCrf(16); Config.setX264Preset('slow'); Config.setPixelFormat('yuv420p');
// Config.setAudioBitrate('320k');
