import React from 'react';
import { AccessibleDialog } from './AccessibleDialog';

export type StoredReport = {id:string;tipo:string;datos:unknown};
const names:Record<string,string>={desde:'Desde',hasta:'Hasta',totales:'Totales',detalle:'Detalle por ruta',
  metodologia:'Metodología',ruta_id:'Identificador de ruta',fecha:'Fecha',rutas:'Rutas completadas',
  distancia_km:'Distancia estimada (km)',co2_kg:'Emisiones estimadas (kg CO₂)',costo_pen:'Costo estimado (PEN)',
  consumo_gal:'Consumo estimado (gal)',energia_kwh:'Energía estimada (kWh)',parametros:'Parámetros conservados',
  config:'Configuración conservada',fuente:'Fuente',vigencia:'Vigencia',ahorro_monetario_pen:'Ahorro comparativo (PEN; negativo = incremento)',
  arboles:'Árboles estimados',creditos:'Créditos estimados',proyectos:'Proyectos',nombre:'Nombre',porcentaje:'Porcentaje',
  aviso:'Aviso',horizonte_anios:'Horizonte (años)',precios_por_galon:'Precios por galón',kg_por_arbol:'Kilogramos por árbol',kg_por_credito:'Kilogramos por crédito'};
function SnapshotValue({value}:{value:unknown}):React.ReactElement {
  if(value===null || value===undefined)return <span>No configurado</span>;
  if(Array.isArray(value))return value.length?<ol>{value.map((item,index)=><li key={index}><SnapshotValue value={item}/></li>)}</ol>:<span>Sin registros</span>;
  if(typeof value==='object')return <dl>{Object.entries(value).map(([key,item])=><div key={key} style={{marginBottom:12}}>
    <dt style={{fontWeight:700}}>{names[key] || key.replace(/_/g,' ')}</dt><dd style={{margin:'4px 0 0 12px'}}><SnapshotValue value={item}/></dd>
  </div>)}</dl>;
  return <span>{typeof value==='boolean'?(value?'Sí':'No'):String(value)}</span>;
}
export function StoredReportDetails({report,onClose}:{report:StoredReport;onClose:()=>void}) {
  return <div className="apple-modal-overlay"><AccessibleDialog className="apple-modal" label="Reporte accesible" onDismiss={onClose}>
    <header style={{display:'flex',gap:12,flexWrap:'wrap',justifyContent:'space-between',alignItems:'center'}}>
      <h2>Reporte accesible</h2><button type="button" className="btn btn-secondary" onClick={onClose}>Cerrar reporte accesible</button>
    </header>
    <p>{report.tipo==='COMPENSACION'?'Propuesta de compensación':'Sostenibilidad y costos'} · Documento histórico guardado.</p>
    <p>Contiene la misma instantánea utilizada para generar el PDF. Los valores no se recalculan con la configuración actual.</p>
    <div style={{overflowWrap:'anywhere',marginTop:16}}><SnapshotValue value={report.datos}/></div>
  </AccessibleDialog></div>;
}
