# coding=utf-8
"""Neon on/off output controller for Mycodo 8.17+."""

import logging

from mycodo.utils.constraints_pass import constraints_pass_positive_value

logger = logging.getLogger(__name__)


WIDGET_INFORMATION = {
    'widget_name_unique': 'widget_hopcore_neon_output',
    'widget_name': 'HOPCORE Neon - Atuador',
    'widget_library': '',
    'no_class': True,
    'message': (
        'Controle manual de um canal de saída liga/desliga. Os comandos passam '
        'pela rota autenticada /output_mod e pelas permissões edit_controllers '
        'do Mycodo. Use intertravamentos físicos e lógicos para cargas críticas.'
    ),
    'widget_width': 6,
    'widget_height': 9,
    'custom_options': [
        {
            'id': 'output',
            'type': 'select_channel',
            'default_value': '',
            'options_select': ['Output_Channels'],
            'name': 'Saída',
            'phrase': 'Selecione o canal de relé ou saída liga/desliga'
        },
        {
            'id': 'label',
            'type': 'text',
            'default_value': 'Exaustor',
            'name': 'Nome',
            'phrase': 'Nome do equipamento conectado'
        },
        {
            'id': 'icon',
            'type': 'select',
            'default_value': 'fas fa-fan',
            'options_select': [
                ('fas fa-fan', 'Exaustor / Ventilador'),
                ('fas fa-tint', 'Umidificador / Água'),
                ('fas fa-shower', 'Irrigação'),
                ('fas fa-lightbulb', 'Iluminação'),
                ('fas fa-fire', 'Aquecimento'),
                ('fas fa-snowflake', 'Refrigeração'),
                ('fas fa-flask', 'Bomba dosadora'),
                ('fas fa-plug', 'Equipamento genérico')
            ],
            'name': 'Ícone',
            'phrase': 'Ícone correspondente ao equipamento'
        },
        {
            'id': 'accent',
            'type': 'select',
            'default_value': '#39f4e6',
            'options_select': [
                ('#39f4e6', 'Ciano'),
                ('#4bb3ff', 'Azul'),
                ('#ac7bff', 'Violeta'),
                ('#56f39a', 'Verde'),
                ('#ffd45c', 'Amarelo'),
                ('#ff607e', 'Vermelho coral')
            ],
            'name': 'Cor',
            'phrase': 'Cor de destaque do atuador'
        },
        {
            'id': 'confirm_commands',
            'type': 'bool',
            'default_value': True,
            'name': 'Confirmar comandos',
            'phrase': 'Solicita confirmação antes de ligar ou desligar'
        },
        {
            'id': 'refresh_seconds',
            'type': 'float',
            'default_value': 5.0,
            'constraints_pass': constraints_pass_positive_value,
            'name': 'Atualização (segundos)',
            'phrase': 'Intervalo de consulta do estado da saída'
        }
    ],
    'widget_dashboard_head': r"""
<style>
.hopcore-neon-card{--hop-accent:#39f4e6;position:relative;display:flex;flex-direction:column;justify-content:space-between;height:100%;min-height:0;padding:.85rem 1rem .95rem;overflow:hidden;color:#eafcff;background:radial-gradient(circle at 92% 4%,color-mix(in srgb,var(--hop-accent) 17%,transparent),transparent 45%),linear-gradient(145deg,rgba(255,255,255,.018),transparent)}
.hopcore-neon-card:before{content:"";position:absolute;top:0;right:0;left:0;height:2px;opacity:.9;background:linear-gradient(90deg,transparent,var(--hop-accent),transparent);box-shadow:0 0 18px var(--hop-accent)}
.hopcore-output-main,.hopcore-output-actions{display:flex;align-items:center}.hopcore-output-main{justify-content:center;gap:1rem}.hopcore-output-actions{justify-content:center;gap:.65rem;flex-wrap:wrap}.hopcore-icon{display:grid;flex:0 0 48px;width:48px;height:48px;place-items:center;border:1px solid color-mix(in srgb,var(--hop-accent) 38%,transparent);border-radius:15px;color:var(--hop-accent);background:color-mix(in srgb,var(--hop-accent) 10%,transparent);transition:box-shadow 180ms ease}.hopcore-icon i{font-size:1.35rem}
.hopcore-output-card.is-active .hopcore-icon{box-shadow:0 0 25px color-mix(in srgb,var(--hop-accent) 32%,transparent)}.hopcore-output-state{color:#eafcff;font-size:clamp(1.55rem,3.3vw,2.65rem);font-weight:760}.hopcore-output-detail{display:block;color:#8aa4b7;font-size:.74rem;font-weight:600}.hopcore-output-actions .btn{min-width:96px;border-radius:10px;font-weight:750}.hopcore-output-actions .hopcore-on{color:#041910;border:1px solid #56f39a;background:#56f39a}.hopcore-output-actions .hopcore-off{color:#eafcff;border:1px solid rgba(255,96,126,.42);background:rgba(255,96,126,.10)}.hopcore-output-actions .btn:disabled{cursor:not-allowed;filter:grayscale(.7);opacity:.45}
.hopcore-output-badge{align-self:center;display:inline-flex;align-items:center;gap:.4rem;padding:.3rem .65rem;border:1px solid rgba(138,164,183,.22);border-radius:999px;color:#8aa4b7;font-size:.72rem;font-weight:700;text-transform:uppercase}.hopcore-output-badge-dot{width:7px;height:7px;border-radius:50%;background:currentColor;box-shadow:0 0 8px currentColor}.hopcore-output-card.is-active .hopcore-output-badge{color:#56f39a;border-color:rgba(86,243,154,.28)}.hopcore-output-card.is-error .hopcore-output-badge{color:#ff607e;border-color:rgba(255,96,126,.30)}
</style>
""",
    'widget_dashboard_title_bar': r"""
<span style="padding-right:.5em">{{widget_options['label']}}</span>
""",
    'widget_dashboard_body': r"""
{% set device_id = '' %}
{% set channel_id = '' %}
{% if widget_options['output'] and ',' in widget_options['output'] %}
  {% set device_id = widget_options['output'].split(',')[0] %}
  {% set channel_id = widget_options['output'].split(',')[1] %}
{% endif %}
<div class="hopcore-neon-card hopcore-output-card" id="hopcore-output-card-{{each_widget.unique_id}}" style="--hop-accent:{{widget_options['accent']}}">
  <div class="hopcore-output-badge"><span class="hopcore-output-badge-dot"></span><span id="hopcore-output-badge-{{each_widget.unique_id}}">Consultando</span></div>
  <div class="hopcore-output-main">
    <div class="hopcore-icon" aria-hidden="true"><i class="{{widget_options['icon']}}"></i></div>
    <div>
      <div class="hopcore-output-state" id="hopcore-output-state-{{each_widget.unique_id}}">--</div>
      <span class="hopcore-output-detail">{{widget_options['label']}}</span>
    </div>
  </div>
  <div class="hopcore-output-actions">
    <button type="button" class="btn hopcore-on" id="hopcore-output-on-{{each_widget.unique_id}}" {% if not device_id or not channel_id %}disabled{% endif %}><i class="fas fa-power-off"></i> Ligar</button>
    <button type="button" class="btn hopcore-off" id="hopcore-output-off-{{each_widget.unique_id}}" {% if not device_id or not channel_id %}disabled{% endif %}><i class="fas fa-stop-circle"></i> Desligar</button>
  </div>
</div>
""",
    'widget_dashboard_js': r"""
function hopcoreSetOutputVisual(widgetId, state, detail) {
  const card = document.getElementById('hopcore-output-card-' + widgetId);
  const stateNode = document.getElementById('hopcore-output-state-' + widgetId);
  const badgeNode = document.getElementById('hopcore-output-badge-' + widgetId);
  if (!card || !stateNode || !badgeNode) return;
  card.classList.remove('is-active', 'is-error');
  if (state === 'on') {
    card.classList.add('is-active');
    stateNode.textContent = 'Ligado';
    badgeNode.textContent = detail || 'Ativo';
  } else if (state === 'off') {
    stateNode.textContent = 'Desligado';
    badgeNode.textContent = detail || 'Inativo';
  } else {
    card.classList.add('is-error');
    stateNode.textContent = '--';
    badgeNode.textContent = detail || 'Sem conexão';
  }
}

function hopcoreGetOutputState(widgetId, outputId, channelId) {
  if (!outputId || !channelId) {
    hopcoreSetOutputVisual(widgetId, 'error', 'Não configurado');
    return;
  }
  $.getJSON('/outputstate_unique_id/' + outputId + '/' + channelId)
    .done(function(state, responseText, jqXHR) {
      if (jqXHR.status === 204 || state === null) {
        hopcoreSetOutputVisual(widgetId, 'error', 'Sem conexão');
      } else if (state === 'off') {
        hopcoreSetOutputVisual(widgetId, 'off', 'Inativo');
      } else {
        const detail = state === 'on' ? 'Ativo' : 'Ativo · ' + Number(state).toFixed(1) + '%';
        hopcoreSetOutputVisual(widgetId, 'on', detail);
      }
    })
    .fail(function() { hopcoreSetOutputVisual(widgetId, 'error', 'Falha de leitura'); });
}

function hopcoreSendOutput(widgetId, outputId, channelId, targetState, requireConfirm) {
  if (!outputId || !channelId) return;
  const actionLabel = targetState === 'on' ? 'ligar' : 'desligar';
  if (requireConfirm && !window.confirm('Deseja ' + actionLabel + ' este equipamento?')) return;
  const onButton = document.getElementById('hopcore-output-on-' + widgetId);
  const offButton = document.getElementById('hopcore-output-off-' + widgetId);
  if (onButton) onButton.disabled = true;
  if (offButton) offButton.disabled = true;
  $.ajax({
    type: 'GET',
    url: '/output_mod/' + outputId + '/' + channelId + '/' + targetState + '/sec/0'
  }).done(function(data) {
    if (String(data).indexOf('SUCCESS') === 0) {
      toastr['success']('Comando confirmado pelo Mycodo');
      setTimeout(function(){hopcoreGetOutputState(widgetId, outputId, channelId);}, 650);
    } else {
      toastr['error'](String(data));
      hopcoreSetOutputVisual(widgetId, 'error', 'Comando recusado');
    }
  }).fail(function() {
    toastr['error']('Não foi possível enviar o comando');
    hopcoreSetOutputVisual(widgetId, 'error', 'Falha no comando');
  }).always(function() {
    if (onButton) onButton.disabled = false;
    if (offButton) offButton.disabled = false;
  });
}
""",
    'widget_dashboard_js_ready': r"""<!-- No shared ready content -->""",
    'widget_dashboard_js_ready_end': r"""
{% set device_id = '' %}
{% set channel_id = '' %}
{% if widget_options['output'] and ',' in widget_options['output'] %}
  {% set device_id = widget_options['output'].split(',')[0] %}
  {% set channel_id = widget_options['output'].split(',')[1] %}
{% endif %}
hopcoreGetOutputState('{{each_widget.unique_id}}', '{{device_id}}', '{{channel_id}}');
{% if device_id and channel_id %}
setInterval(function(){hopcoreGetOutputState('{{each_widget.unique_id}}', '{{device_id}}', '{{channel_id}}');}, {{widget_options['refresh_seconds']}} * 1000);
document.getElementById('hopcore-output-on-{{each_widget.unique_id}}').addEventListener('click', function(){
  hopcoreSendOutput('{{each_widget.unique_id}}', '{{device_id}}', '{{channel_id}}', 'on', {% if widget_options['confirm_commands'] %}true{% else %}false{% endif %});
});
document.getElementById('hopcore-output-off-{{each_widget.unique_id}}').addEventListener('click', function(){
  hopcoreSendOutput('{{each_widget.unique_id}}', '{{device_id}}', '{{channel_id}}', 'off', {% if widget_options['confirm_commands'] %}true{% else %}false{% endif %});
});
{% endif %}
"""
}
