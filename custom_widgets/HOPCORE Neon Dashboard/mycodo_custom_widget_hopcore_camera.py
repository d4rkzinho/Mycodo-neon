# coding=utf-8
"""Neon live-camera card for stream-capable Mycodo cameras."""

import logging

logger = logging.getLogger(__name__)


WIDGET_INFORMATION = {
    'widget_name_unique': 'widget_hopcore_neon_camera',
    'widget_name': 'HOPCORE Neon - Câmera ao vivo',
    'widget_library': '',
    'no_class': True,
    'message': (
        'Exibe o stream autenticado /video_feed do Mycodo. A câmera selecionada '
        'precisa oferecer transmissão ao vivo. Para câmeras apenas fotográficas '
        'ou timelapse, use o widget Câmera nativo, que também recebe o tema Neon.'
    ),
    'widget_width': 9,
    'widget_height': 16,
    'custom_options': [
        {
            'id': 'camera_id',
            'type': 'select_device',
            'default_value': '',
            'options_select': ['Camera'],
            'name': 'Câmera',
            'phrase': 'Selecione uma câmera compatível com transmissão ao vivo'
        },
        {
            'id': 'label',
            'type': 'text',
            'default_value': 'Cultivo ao vivo',
            'name': 'Nome',
            'phrase': 'Identificação apresentada sobre a imagem'
        },
        {
            'id': 'object_fit',
            'type': 'select',
            'default_value': 'cover',
            'options_select': [
                ('cover', 'Preencher cartão'),
                ('contain', 'Mostrar imagem completa')
            ],
            'name': 'Ajuste da imagem',
            'phrase': 'Define como o vídeo ocupa o cartão'
        }
    ],
    'widget_dashboard_head': r"""
<style>
.hopcore-camera{position:relative;width:100%;height:100%;min-height:0;overflow:hidden;color:#eafcff;background:#030910}.hopcore-camera:after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(3,9,16,.18),transparent 35%,rgba(3,9,16,.52))}.hopcore-camera img{display:block;width:100%;height:100%;background:#030910}.hopcore-camera-overlay{position:absolute;z-index:2;right:.8rem;bottom:.75rem;left:.8rem;display:flex;align-items:flex-end;justify-content:space-between;gap:.8rem}.hopcore-camera-copy strong,.hopcore-camera-copy span{display:block;text-shadow:0 2px 8px rgba(0,0,0,.75)}.hopcore-camera-copy strong{font-size:.95rem}.hopcore-camera-copy span{color:#b5c8d4;font-size:.72rem}.hopcore-live-pill{display:inline-flex;align-items:center;gap:.38rem;padding:.3rem .58rem;border:1px solid rgba(255,96,126,.35);border-radius:999px;color:#ff8ca2;background:rgba(5,11,20,.72);font-size:.68rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;backdrop-filter:blur(8px)}.hopcore-live-dot{width:7px;height:7px;border-radius:50%;background:#ff607e;box-shadow:0 0 10px #ff607e;animation:hopcore-camera-live 1.6s ease-in-out infinite}.hopcore-camera-error{position:absolute;z-index:3;inset:0;display:none;place-items:center;padding:1rem;color:#8aa4b7;text-align:center;background:#07111d}.hopcore-camera-error.is-visible{display:grid}@keyframes hopcore-camera-live{50%{opacity:.35}}@media(prefers-reduced-motion:reduce){.hopcore-live-dot{animation:none}}
</style>
""",
    'widget_dashboard_title_bar': r"""
<span style="padding-right:.5em"><i class="fas fa-video"></i> {{widget_options['label']}}</span>
""",
    'widget_dashboard_body': r"""
<div class="hopcore-camera">
  <img id="hopcore-camera-image-{{each_widget.unique_id}}" src="" alt="Transmissão {{widget_options['label']}}" style="object-fit:{{widget_options['object_fit']}}">
  <div class="hopcore-camera-error" id="hopcore-camera-error-{{each_widget.unique_id}}">
    <div><i class="fas fa-video-slash fa-2x"></i><br><br><span>Stream indisponível. Verifique se a câmera oferece vídeo ao vivo.</span></div>
  </div>
  <div class="hopcore-camera-overlay">
    <div class="hopcore-camera-copy"><strong>{{widget_options['label']}}</strong><span>Fluxo fornecido pelo Mycodo</span></div>
    <span class="hopcore-live-pill"><span class="hopcore-live-dot"></span>Ao vivo</span>
  </div>
</div>
""",
    'widget_dashboard_js': r"""
function hopcoreStartCamera(widgetId, cameraId) {
  const image = document.getElementById('hopcore-camera-image-' + widgetId);
  const error = document.getElementById('hopcore-camera-error-' + widgetId);
  if (!image || !error) return;
  if (!cameraId) {
    error.classList.add('is-visible');
    return;
  }
  image.addEventListener('load', function(){ error.classList.remove('is-visible'); });
  image.addEventListener('error', function(){ error.classList.add('is-visible'); });
  image.src = '/video_feed/' + cameraId;
}
""",
    'widget_dashboard_js_ready': r"""<!-- No shared ready content -->""",
    'widget_dashboard_js_ready_end': r"""
hopcoreStartCamera('{{each_widget.unique_id}}', '{{widget_options['camera_id']}}');
"""
}
