# coding=utf-8
"""Configurable neon measurement card for Mycodo 8.17+."""

import logging

from mycodo.utils.constraints_pass import constraints_pass_positive_value

logger = logging.getLogger(__name__)


WIDGET_INFORMATION = {
    'widget_name_unique': 'widget_hopcore_neon_measurement',
    'widget_name': 'HOPCORE Neon - Sensor',
    'widget_library': '',
    'no_class': True,
    'message': (
        'Cartão de medição conectado ao endpoint /last do Mycodo. Configure uma '
        'instância para cada variável (temperatura, umidade, VPD, pH e EC). '
        'Valores fora dos limites recebem alerta visual; nenhuma automação é '
        'alterada por este widget.'
    ),
    'widget_width': 5,
    'widget_height': 9,
    'custom_options': [
        {
            'id': 'measurement',
            'type': 'select_measurement',
            'default_value': '',
            'options_select': [
                'Input',
                'Function',
                'Output_Channels_Measurements',
                'PID'
            ],
            'name': 'Medição',
            'phrase': 'Selecione a medição real que será exibida'
        },
        {
            'id': 'label',
            'type': 'text',
            'default_value': 'Temperatura',
            'name': 'Nome',
            'phrase': 'Nome curto apresentado no cartão'
        },
        {
            'id': 'icon',
            'type': 'select',
            'default_value': 'fas fa-thermometer-half',
            'options_select': [
                ('fas fa-thermometer-half', 'Temperatura'),
                ('fas fa-tint', 'Umidade / Água'),
                ('fas fa-cloud', 'VPD / Ar'),
                ('fas fa-vial', 'pH'),
                ('fas fa-bolt', 'EC / Energia'),
                ('fas fa-sun', 'Luz'),
                ('fas fa-wind', 'Ventilação'),
                ('fas fa-seedling', 'Planta'),
                ('fas fa-chart-line', 'Genérico')
            ],
            'name': 'Ícone',
            'phrase': 'Ícone associado à variável'
        },
        {
            'id': 'accent',
            'type': 'select',
            'default_value': '#ff607e',
            'options_select': [
                ('#ff607e', 'Vermelho coral'),
                ('#4bb3ff', 'Azul'),
                ('#ac7bff', 'Violeta'),
                ('#56f39a', 'Verde'),
                ('#ffd45c', 'Amarelo'),
                ('#39f4e6', 'Ciano')
            ],
            'name': 'Cor',
            'phrase': 'Cor de destaque do cartão'
        },
        {
            'id': 'minimum',
            'type': 'float',
            'default_value': 22.0,
            'name': 'Limite mínimo',
            'phrase': 'Abaixo deste valor o cartão entra em alerta'
        },
        {
            'id': 'maximum',
            'type': 'float',
            'default_value': 26.0,
            'name': 'Limite máximo',
            'phrase': 'Acima deste valor o cartão entra em alerta'
        },
        {
            'id': 'decimal_places',
            'type': 'integer',
            'default_value': 1,
            'name': 'Casas decimais',
            'phrase': 'Precisão visual do valor'
        },
        {
            'id': 'measurement_max_age',
            'type': 'integer',
            'default_value': 120,
            'constraints_pass': constraints_pass_positive_value,
            'name': 'Idade máxima (segundos)',
            'phrase': 'Medições mais antigas serão consideradas indisponíveis'
        },
        {
            'id': 'refresh_seconds',
            'type': 'float',
            'default_value': 10.0,
            'constraints_pass': constraints_pass_positive_value,
            'name': 'Atualização (segundos)',
            'phrase': 'Intervalo entre consultas ao Mycodo'
        }
    ],
    'widget_dashboard_head': r"""
<style>
.hopcore-neon-card{--hop-accent:#39f4e6;position:relative;display:flex;flex-direction:column;justify-content:space-between;height:100%;min-height:0;padding:.85rem 1rem .95rem;overflow:hidden;color:#eafcff;background:radial-gradient(circle at 92% 4%,color-mix(in srgb,var(--hop-accent) 17%,transparent),transparent 45%),linear-gradient(145deg,rgba(255,255,255,.018),transparent)}
.hopcore-neon-card:before{content:"";position:absolute;top:0;right:0;left:0;height:2px;opacity:.9;background:linear-gradient(90deg,transparent,var(--hop-accent),transparent);box-shadow:0 0 18px var(--hop-accent)}
.hopcore-card-top,.hopcore-card-footer{display:flex;align-items:center}.hopcore-card-top{justify-content:space-between;gap:.75rem}.hopcore-icon{display:grid;flex:0 0 44px;width:44px;height:44px;place-items:center;border:1px solid color-mix(in srgb,var(--hop-accent) 38%,transparent);border-radius:14px;color:var(--hop-accent);background:color-mix(in srgb,var(--hop-accent) 10%,transparent)}.hopcore-icon i{font-size:1.25rem}
.hopcore-status{display:inline-flex;align-items:center;gap:.4rem;min-width:0;padding:.28rem .55rem;border:1px solid rgba(138,164,183,.22);border-radius:999px;color:#8aa4b7;background:rgba(0,0,0,.16);font-size:.72rem;font-weight:700;letter-spacing:.045em;text-transform:uppercase}.hopcore-status-dot{width:7px;height:7px;border-radius:50%;background:currentColor;box-shadow:0 0 8px currentColor}
.hopcore-value-line{display:flex;align-items:baseline;justify-content:center;min-height:0;margin:auto 0;overflow:hidden}.hopcore-value{max-width:100%;overflow:hidden;color:#eafcff;font-size:clamp(2rem,4.6vw,4.35rem);font-weight:760;letter-spacing:-.055em;line-height:1;text-overflow:ellipsis;text-shadow:0 0 28px color-mix(in srgb,var(--hop-accent) 23%,transparent);white-space:nowrap}.hopcore-unit{margin-left:.35rem;color:var(--hop-accent);font-size:clamp(.9rem,1.6vw,1.35rem);font-weight:720}
.hopcore-card-footer{justify-content:space-between;gap:.7rem;color:#8aa4b7;font-size:.74rem}.hopcore-card-footer a{color:var(--hop-accent);font-weight:700}.hopcore-range{height:4px;margin:.55rem 0 .7rem;overflow:hidden;border-radius:999px;background:rgba(138,164,183,.16)}.hopcore-range-fill{width:50%;height:100%;border-radius:inherit;background:var(--hop-accent);box-shadow:0 0 12px var(--hop-accent);transition:width 260ms ease}
.hopcore-neon-card.is-ok .hopcore-status{color:#56f39a;border-color:rgba(86,243,154,.26)}.hopcore-neon-card.is-warning .hopcore-status{color:#ffd45c;border-color:rgba(255,212,92,.28)}.hopcore-neon-card.is-alert .hopcore-status{color:#ff607e;border-color:rgba(255,96,126,.32);animation:hopcore-alert-pulse 1.8s ease-in-out infinite}.hopcore-neon-card.is-offline .hopcore-status{color:#8aa4b7}
@keyframes hopcore-alert-pulse{0%,100%{box-shadow:0 0 0 rgba(255,96,126,0)}50%{box-shadow:0 0 22px rgba(255,96,126,.14)}}
@media(max-width:768px){.hopcore-value{font-size:clamp(2rem,14vw,3.4rem)}}
@media(prefers-reduced-motion:reduce){.hopcore-neon-card.is-alert .hopcore-status{animation:none}.hopcore-range-fill{transition:none}}
</style>
""",
    'widget_dashboard_title_bar': r"""
<span style="padding-right:.5em">{{widget_options['label']}}</span>
""",
    'widget_dashboard_body': r"""
{% set device_id = '' %}
{% set measurement_id = '' %}
{% if widget_options['measurement'] and ',' in widget_options['measurement'] %}
  {% set device_id = widget_options['measurement'].split(',')[0] %}
  {% set measurement_id = widget_options['measurement'].split(',')[1] %}
{% endif %}
<div class="hopcore-neon-card is-offline" id="hopcore-card-{{each_widget.unique_id}}" style="--hop-accent:{{widget_options['accent']}}">
  <div class="hopcore-card-top">
    <div class="hopcore-icon" aria-hidden="true"><i class="{{widget_options['icon']}}"></i></div>
    <div class="hopcore-status"><span class="hopcore-status-dot"></span><span id="hopcore-status-{{each_widget.unique_id}}">Aguardando</span></div>
  </div>
  <div class="hopcore-value-line" aria-live="polite">
    <span class="hopcore-value" id="hopcore-value-{{each_widget.unique_id}}">--</span>
    <span class="hopcore-unit">
    {%- if measurement_id and measurement_id in dict_measure_units and dict_measure_units[measurement_id] in dict_units and dict_units[dict_measure_units[measurement_id]]['unit'] -%}
      {{dict_units[dict_measure_units[measurement_id]]['unit']}}
    {%- endif -%}
    </span>
  </div>
  <div class="hopcore-range" role="presentation"><div class="hopcore-range-fill" id="hopcore-range-{{each_widget.unique_id}}"></div></div>
  <div class="hopcore-card-footer">
    <span id="hopcore-time-{{each_widget.unique_id}}">Sem leitura recente</span>
    <a href="/graph-async" title="Abrir histórico"><i class="fas fa-chart-line"></i> Histórico</a>
  </div>
</div>
""",
    'widget_dashboard_js': r"""
function hopcoreMeasurementState(widgetId, state, label) {
  const card = document.getElementById('hopcore-card-' + widgetId);
  const status = document.getElementById('hopcore-status-' + widgetId);
  if (!card || !status) return;
  card.classList.remove('is-ok', 'is-warning', 'is-alert', 'is-offline');
  card.classList.add('is-' + state);
  status.textContent = label;
}

function hopcoreGetMeasurement(widgetId, uniqueId, measureType, measurementId, maxAge, decimals, minimum, maximum) {
  const valueNode = document.getElementById('hopcore-value-' + widgetId);
  const timeNode = document.getElementById('hopcore-time-' + widgetId);
  const rangeNode = document.getElementById('hopcore-range-' + widgetId);
  if (!uniqueId || !measurementId) {
    if (valueNode) valueNode.textContent = '--';
    if (timeNode) timeNode.textContent = 'Configure uma medição';
    hopcoreMeasurementState(widgetId, 'offline', 'Não configurado');
    return;
  }
  const url = '/last/' + uniqueId + '/' + measureType + '/' + measurementId + '/' + String(maxAge);
  $.ajax(url, {
    success: function(data, responseText, jqXHR) {
      if (jqXHR.status === 204 || !Array.isArray(data) || data.length < 2) {
        if (valueNode) valueNode.textContent = '--';
        if (timeNode) timeNode.textContent = 'Leitura indisponível';
        hopcoreMeasurementState(widgetId, 'offline', 'Sem dados');
        return;
      }
      const value = Number(data[1]);
      if (!Number.isFinite(value)) {
        hopcoreMeasurementState(widgetId, 'offline', 'Dado inválido');
        return;
      }
      const safeDecimals = Math.max(0, Math.min(6, Number(decimals) || 0));
      if (valueNode) valueNode.textContent = value.toFixed(safeDecimals);
      if (timeNode) timeNode.textContent = epoch_to_timestamp(Number(data[0]) * 1000);

      const span = maximum - minimum;
      if (rangeNode) {
        const ratio = span > 0 ? (value - minimum) / span : 0.5;
        rangeNode.style.width = String(Math.max(0, Math.min(1, ratio)) * 100) + '%';
      }
      if (!(span > 0)) {
        hopcoreMeasurementState(widgetId, 'warning', 'Revisar limites');
      } else if (value < minimum || value > maximum) {
        hopcoreMeasurementState(widgetId, 'alert', value < minimum ? 'Abaixo do alvo' : 'Acima do alvo');
      } else {
        const margin = span * 0.08;
        const nearEdge = value <= minimum + margin || value >= maximum - margin;
        hopcoreMeasurementState(widgetId, nearEdge ? 'warning' : 'ok', nearEdge ? 'Próximo do limite' : 'Ideal');
      }
    },
    error: function() {
      if (valueNode) valueNode.textContent = '--';
      if (timeNode) timeNode.textContent = 'Falha de comunicação';
      hopcoreMeasurementState(widgetId, 'offline', 'Desconectado');
    }
  });
}
""",
    'widget_dashboard_js_ready': r"""<!-- No shared ready content -->""",
    'widget_dashboard_js_ready_end': r"""
{% set device_id = '' %}
{% set measurement_id = '' %}
{% if widget_options['measurement'] and ',' in widget_options['measurement'] %}
  {% set device_id = widget_options['measurement'].split(',')[0] %}
  {% set measurement_id = widget_options['measurement'].split(',')[1] %}
{% endif %}
{% for each_input in input if each_input.unique_id == device_id %}
hopcoreGetMeasurement('{{each_widget.unique_id}}', '{{each_input.unique_id}}', 'input', '{{measurement_id}}', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});
setInterval(function(){hopcoreGetMeasurement('{{each_widget.unique_id}}', '{{each_input.unique_id}}', 'input', '{{measurement_id}}', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});}, {{widget_options['refresh_seconds']}} * 1000);
{% endfor %}
{% for each_function in function if each_function.unique_id == device_id %}
hopcoreGetMeasurement('{{each_widget.unique_id}}', '{{each_function.unique_id}}', 'function', '{{measurement_id}}', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});
setInterval(function(){hopcoreGetMeasurement('{{each_widget.unique_id}}', '{{each_function.unique_id}}', 'function', '{{measurement_id}}', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});}, {{widget_options['refresh_seconds']}} * 1000);
{% endfor %}
{% for each_output in output if each_output.unique_id == device_id %}
hopcoreGetMeasurement('{{each_widget.unique_id}}', '{{each_output.unique_id}}', 'output', '{{measurement_id}}', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});
setInterval(function(){hopcoreGetMeasurement('{{each_widget.unique_id}}', '{{each_output.unique_id}}', 'output', '{{measurement_id}}', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});}, {{widget_options['refresh_seconds']}} * 1000);
{% endfor %}
{% for each_pid in pid if each_pid.unique_id == device_id %}
hopcoreGetMeasurement('{{each_widget.unique_id}}', '{{each_pid.unique_id}}', 'pid', '{{measurement_id}}', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});
setInterval(function(){hopcoreGetMeasurement('{{each_widget.unique_id}}', '{{each_pid.unique_id}}', 'pid', '{{measurement_id}}', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});}, {{widget_options['refresh_seconds']}} * 1000);
{% endfor %}
{% if not device_id or not measurement_id %}
hopcoreGetMeasurement('{{each_widget.unique_id}}', '', '', '', {{widget_options['measurement_max_age']}}, {{widget_options['decimal_places']}}, {{widget_options['minimum']}}, {{widget_options['maximum']}});
{% endif %}
"""
}
