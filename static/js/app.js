const map = L.map('map').setView([28.639,77.222], 13);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
  maxZoom:19, attribution:'&copy; OpenStreetMap contributors'
}).addTo(map);
const layers = L.layerGroup().addTo(map);
const colors = {Low:'#1caa75',Medium:'#f4a62a',High:'#dc4b4b'};
const form = document.getElementById('routeForm');
form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const status = document.getElementById('status');
  const button = form.querySelector('button');
  const time = document.getElementById('hour').value;
  if (!time) {status.textContent='Choose a departure time.';return;}
  const payload = {
    source:document.getElementById('source').value,
    destination:document.getElementById('destination').value,
    hour:Number(time.split(':')[0]),
    day_of_week:Number(document.getElementById('day').value),
    rain:Number(document.getElementById('rain').value)
  };
  button.disabled=true;status.textContent='Calculating route...';
  try {
    const response = await fetch('/api/route', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Request failed');
    layers.clearLayers();
    data.segments.forEach(s => {
      L.polyline(s.coordinates,{color:colors[s.congestion],weight:6,opacity:0.75})
        .bindPopup(`${s.congestion} congestion · ${s.time_min} min (simulated)`).addTo(layers);
    });
    L.polyline(data.fastest.coordinates,{color:'#2866f2',weight:9,opacity:0.95})
      .bindPopup('Fastest predicted route').addTo(layers);
    data.fastest.coordinates.forEach((point,i)=>{
      L.circleMarker(point,{radius:6,color:'#142e50',fillColor:'#fff',fillOpacity:1,weight:2})
        .bindTooltip(data.fastest.names[i]).addTo(layers);
    });
    map.fitBounds(L.latLngBounds(data.fastest.coordinates).pad(0.25));
    document.getElementById('routeNames').textContent=data.fastest.names.join(' → ');
    document.getElementById('eta').textContent=data.fastest.time_min+' min';
    document.getElementById('distance').textContent=data.fastest.distance_km+' km';
    document.getElementById('saved').textContent=data.time_saved_min+' min';
    document.getElementById('comparison').textContent=`Shortest-distance route: ${data.shortest_distance.names.join(' → ')} (${data.shortest_distance.time_min} min, ${data.shortest_distance.distance_km} km)`;
    document.getElementById('results').hidden=false;
    status.textContent='';
  } catch(error) {status.textContent=error.message;}
  finally {button.disabled=false;}
});
form.requestSubmit();
