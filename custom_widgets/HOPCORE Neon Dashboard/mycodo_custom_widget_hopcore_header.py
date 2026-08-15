# coding=utf-8
"""HOPCORE Neon dashboard header for Mycodo 8.17+."""

import logging

from mycodo.utils.constraints_pass import constraints_pass_positive_value

logger = logging.getLogger(__name__)


WIDGET_INFORMATION = {
    'widget_name_unique': 'widget_hopcore_neon_header',
    'widget_name': 'HOPCORE Neon - Cabeçalho',
    'widget_library': '',
    'no_class': True,
    'message': (
        'Cabeçalho responsivo para o painel HOPCORE. Os atalhos usam páginas '
        'autenticadas do próprio Mycodo. Para aplicar o tema em todas as telas, '
        'use também o arquivo hopcore_neon.css em Configurar > Geral > CSS personalizado.'
    ),
    'widget_width': 24,
    'widget_height': 5,
    'custom_options': [
        {
            'id': 'title',
            'type': 'text',
            'default_value': 'HOPCORE',
            'name': 'Título',
            'phrase': 'Nome exibido no cabeçalho'
        },
        {
            'id': 'subtitle',
            'type': 'text',
            'default_value': 'Cultivo hidropônico inteligente',
            'name': 'Subtítulo',
            'phrase': 'Descrição curta do ambiente de cultivo'
        },
        {
            'id': 'refresh_seconds',
            'type': 'float',
            'default_value': 30.0,
            'constraints_pass': constraints_pass_positive_value,
            'name': 'Atualização (segundos)',
            'phrase': 'Intervalo de atualização do relógio e estado de conexão'
        }
    ],
    'widget_dashboard_head': r"""
<style>
.hopcore-header-card{display:flex;align-items:center;justify-content:space-between;gap:1rem;height:100%;padding:.8rem 1rem;color:#eafcff;background:radial-gradient(circle at 10% 0,rgba(57,244,230,.10),transparent 42%)}
.hopcore-header-main,.hopcore-header-links{display:flex;align-items:center}.hopcore-header-main{min-width:0;gap:.85rem}.hopcore-header-links{justify-content:flex-end;gap:.45rem;flex-wrap:wrap}
.hopcore-brand-mark{display:grid;flex:0 0 42px;width:42px;height:42px;place-items:center;border:1px solid rgba(57,244,230,.4);border-radius:14px;color:#39f4e6;background:rgba(57,244,230,.08);box-shadow:0 0 25px rgba(57,244,230,.12)}
.hopcore-brand-copy{min-width:0}.hopcore-brand-copy strong,.hopcore-brand-copy span{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.hopcore-brand-copy strong{font-size:1.05rem;letter-spacing:.05em}.hopcore-brand-copy span{color:#8aa4b7;font-size:.75rem}
.hopcore-quick-link{padding:.42rem .65rem;border:1px solid rgba(138,164,183,.18);border-radius:9px;color:#8aa4b7;background:rgba(255,255,255,.025);font-size:.75rem;font-weight:650}.hopcore-quick-link:hover{color:#39f4e6;border-color:rgba(57,244,230,.32);text-decoration:none}
.hopcore-connection{display:inline-flex;align-items:center;gap:.35rem;color:#56f39a}.hopcore-connection.is-offline{color:#ff607e}.hopcore-connection-dot{width:7px;height:7px;border-radius:50%;background:currentColor;box-shadow:0 0 8px currentColor}
@media(max-width:768px){.hopcore-header-card{align-items:flex-start;flex-direction:column}.hopcore-header-links{justify-content:flex-start}}
</style>
""",
    'widget_dashboard_title_bar': r"""
<span style="padding-right:.5em">Central de cultivo</span>
""",
    'widget_dashboard_body': r"""
<div class="hopcore-header-card">
  <div class="hopcore-header-main">
    <div class="hopcore-brand-mark" aria-hidden="true"><i class="fas fa-leaf"></i></div>
    <div class="hopcore-brand-copy">
      <strong>{{widget_options['title']}}</strong>
      <span>{{widget_options['subtitle']}} · <span id="hopcore-clock-{{each_widget.unique_id}}">--:--</span></span>
    </div>
  </div>
  <div class="hopcore-header-links" aria-label="Atalhos do sistema">
    <span class="hopcore-connection" id="hopcore-connection-{{each_widget.unique_id}}"><span class="hopcore-connection-dot"></span><span class="hopcore-connection-label">Conectado</span></span>
    <a class="hopcore-quick-link" href="/input"><i class="fas fa-thermometer-half"></i> Sensores</a>
    <a class="hopcore-quick-link" href="/output"><i class="fas fa-bolt"></i> Atuadores</a>
    <a class="hopcore-quick-link" href="/graph-async"><i class="fas fa-chart-line"></i> Histórico</a>
    <a class="hopcore-quick-link" href="/camera"><i class="fas fa-camera"></i> Câmera</a>
  </div>
</div>
""",
    'widget_dashboard_js': r"""
function hopcoreUpdateHeader(widgetId) {
  const clock = document.getElementById('hopcore-clock-' + widgetId);
  const connection = document.getElementById('hopcore-connection-' + widgetId);
  if (clock) {
    clock.textContent = new Intl.DateTimeFormat('pt-BR', {
      hour: '2-digit', minute: '2-digit', second: '2-digit'
    }).format(new Date());
  }
  if (connection) {
    const online = navigator.onLine;
    connection.classList.toggle('is-offline', !online);
    const label = connection.querySelector('.hopcore-connection-label');
    if (label) label.textContent = online ? 'Conectado' : 'Sem rede';
  }
}
""",
    'widget_dashboard_js_ready': r"""<!-- No shared ready content -->""",
    'widget_dashboard_js_ready_end': r"""
hopcoreUpdateHeader('{{each_widget.unique_id}}');
setInterval(function () {
  hopcoreUpdateHeader('{{each_widget.unique_id}}');
}, {{widget_options['refresh_seconds']}} * 1000);
window.addEventListener('online', function () { hopcoreUpdateHeader('{{each_widget.unique_id}}'); });
window.addEventListener('offline', function () { hopcoreUpdateHeader('{{each_widget.unique_id}}'); });
"""
}
