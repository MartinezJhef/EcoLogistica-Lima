import type { Marker, Map as LeafletMap, PopupEvent } from 'leaflet';

/** API values remain text when interpolated into Leaflet HTML. */
export const escapeHtml = (value: unknown): string => String(value ?? '').replace(/[&<>"']/g, character => (
  {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[character] || character
));

/** Give both image and div markers a descriptive name in the platform tree. */
export function labelMapMarker(marker: Marker, label: string): Marker {
  marker.options.title=label;marker.options.alt=label;
  const activate=(event:KeyboardEvent)=>{
    if(event.key==='Enter' || event.key===' '){
      event.preventDefault();event.stopPropagation();
      if(!event.repeat)marker.fire('click',{originalEvent:event,latlng:marker.getLatLng()});
    }
  };
  const apply=()=>{
    const element=marker.getElement();element?.setAttribute('aria-label',label);
    element?.addEventListener('keydown',activate);
  };
  marker.on('add',apply);apply();
  return marker;
}

/** Keep third-party controls in the document's language. */
export function localizeMap(map:LeafletMap):LeafletMap {
  for(const [selector,label] of [['.leaflet-control-zoom-in','Acercar mapa'],['.leaflet-control-zoom-out','Alejar mapa']]){
    const control=map.getContainer().querySelector(selector);control?.setAttribute('aria-label',label);control?.setAttribute('title',label);
  }
  map.on('popupopen',event=>{
    const close=(event as PopupEvent).popup.getElement()?.querySelector('.leaflet-popup-close-button');
    close?.setAttribute('aria-label','Cerrar información del mapa');close?.setAttribute('title','Cerrar información del mapa');
  });
  return map;
}
