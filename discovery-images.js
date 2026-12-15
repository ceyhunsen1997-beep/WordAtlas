/* WordAtlas: article-linked Commons image resolver. No fair-use or unverified images. */
const discoveryImageArticles=Object.freeze({
  "PISA": "Leaning Tower of Pisa",
  "PETRA": "Petra",
  "MONA LISA": "Mona Lisa",
  "EIFFEL TOWER": "Eiffel Tower",
  "HAGIA SOPHIA": "Hagia Sophia",
  "ANGKOR WAT": "Angkor Wat",
  "BIG BEN": "Big Ben",
  "TAJ MAHAL": "Taj Mahal",
  "COLOSSEUM": "Colosseum",
  "PANTHEON": "Pantheon, Rome",
  "ALHAMBRA": "Alhambra",
  "PARTHENON": "Parthenon",
  "STONEHENGE": "Stonehenge",
  "MACHU PICCHU": "Machu Picchu",
  "STARRY NIGHT": "The Starry Night",
  "VERSAILLES": "Palace of Versailles",
  "SAGRADA FAMILIA": "Sagrada Família",
  "ROSETTA STONE": "Rosetta Stone",
  "PYRAMIDS": "Great Pyramid of Giza",
  "SPHINX": "Great Sphinx of Giza",
  "ACROPOLIS": "Acropolis of Athens",
  "TOWER BRIDGE": "Tower Bridge",
  "LONDON EYE": "London Eye",
  "GREAT WALL": "Great Wall of China",
  "MOAI": "Moai",
  "MOUNT FUJI": "Mount Fuji",
  "NIAGARA": "Niagara Falls",
  "ULURU": "Uluru",
  "BLUE MOSQUE": "Blue Mosque, Istanbul",
  "NOTRE DAME": "Notre-Dame de Paris",
  "SISTINE CHAPEL": "Sistine Chapel",
  "TREVI FOUNTAIN": "Trevi Fountain",
  "POMPEII": "Pompeii",
  "LITTLE MERMAID": "The Little Mermaid (statue)",
  "ALCATRAZ": "Alcatraz Island",
  "CHICHEN ITZA": "Chichen Itza",
  "TIKAL": "Tikal",
  "BOROBUDUR": "Borobudur",
  "PRAMBANAN": "Prambanan",
  "BAGAN": "Bagan",
  "LALIBELA": "Rock-Hewn Churches, Lalibela",
  "ABU SIMBEL": "Abu Simbel temples",
  "KARNAK": "Karnak",
  "LUXOR TEMPLE": "Luxor Temple",
  "VALLEY OF KINGS": "Valley of the Kings",
  "EPHESUS": "Ephesus",
  "GOBEKLI TEPE": "Göbekli Tepe",
  "CAPPADOCIA": "Cappadocia",
  "NEMRUT": "Mount Nemrut",
  "HATTUSA": "Hattusa",
  "PERGAMON": "Pergamon",
  "ASPENDOS": "Aspendos",
  "THE SCREAM": "The Scream",
  "SUNFLOWERS": "Sunflowers (Van Gogh series)",
  "GIRL WITH A PEARL": "Girl with a Pearl Earring",
  "THE KISS": "The Kiss (Klimt)",
  "GUERNICA": "Guernica (Picasso)",
  "THE BIRTH OF VENUS": "The Birth of Venus (Botticelli)",
  "THE LAST SUPPER": "The Last Supper (Leonardo)",
  "DAVID": "David (Michelangelo)",
  "PIETA": "Pietà (Michelangelo)",
  "THE THINKER": "The Thinker",
  "THE GREAT WAVE": "The Great Wave off Kanagawa",
  "LAS MENINAS": "Las Meninas",
  "THE NIGHT WATCH": "The Night Watch",
  "THE PERSISTENCE OF MEMORY": "The Persistence of Memory",
  "AMERICAN GOTHIC": "American Gothic",
  "NIGHTHAWKS": "Nighthawks (Hopper)",
  "THE SCHOOL OF ATHENS": "The School of Athens",
  "PETRONAS TOWERS": "Petronas Towers",
  "BURJ KHALIFA": "Burj Khalifa",
  "SYDNEY OPERA HOUSE": "Sydney Opera House",
  "GOLDEN GATE": "Golden Gate Bridge",
  "BROOKLYN BRIDGE": "Brooklyn Bridge",
  "GUGGENHEIM BILBAO": "Guggenheim Museum Bilbao",
  "FALLINGWATER": "Fallingwater",
  "VILLA SAVOYE": "Villa Savoye",
  "BAUHAUS": "Bauhaus Dessau",
  "POMPIDOU CENTRE": "Centre Pompidou",
  "CRYSTAL PALACE": "The Crystal Palace",
  "BRANDENBURG GATE": "Brandenburg Gate",
  "REICHSTAG": "Reichstag building",
  "ATOMIUM": "Atomium",
  "HABITAT SIXTY SEVEN": "Habitat 67",
  "MARINA BAY SANDS": "Marina Bay Sands",
  "MILLAU VIADUCT": "Millau Viaduct",
  "DOME OF THE ROCK": "Dome of the Rock",
  "SAINT BASIL": "Saint Basil's Cathedral",
  "CHARTRES": "Chartres Cathedral",
  "MONT SAINT MICHEL": "Mont-Saint-Michel",
  "DURHAM CATHEDRAL": "Durham Cathedral",
  "COLOGNE CATHEDRAL": "Cologne Cathedral",
  "SAN VITALE": "Basilica of San Vitale",
  "TOPKAPI PALACE": "Topkapı Palace",
  "DOLMABAHCE": "Dolmabahçe Palace",
  "ISFAHAN SQUARE": "Naqsh-e Jahan Square",
  "PERSEPOLIS": "Persepolis",
  "SAMARKAND": "Samarkand",
  "BUKHARA": "Bukhara",
  "ITCHAN KALA": "Itchan Kala",
  "POTALA PALACE": "Potala Palace",
  "FORBIDDEN CITY": "Forbidden City",
  "TEMPLE OF HEAVEN": "Temple of Heaven",
  "BAYEUX TAPESTRY": "Bayeux Tapestry",
  "BOOK OF KELLS": "Book of Kells",
  "TERRACOTTA ARMY": "Terracotta Army",
  "MASK OF TUTANKHAMUN": "Mask of Tutankhamun",
  "NEFERTITI BUST": "Nefertiti Bust",
  "WINGED VICTORY": "Winged Victory of Samothrace",
  "VENUS DE MILO": "Venus de Milo",
  "DISCOBOLUS": "Discobolus",
  "LAOCOON": "Laocoön and His Sons",
  "AUGUSTUS OF PRIMA PORTA": "Augustus of Prima Porta",
  "ARA PACIS": "Ara Pacis",
  "TRAJAN COLUMN": "Trajan's Column",
  "ARCH OF TITUS": "Arch of Titus",
  "PORTLAND VASE": "Portland Vase",
  "SUTTON HOO HELMET": "Sutton Hoo helmet",
  "ISHTAR GATE": "Ishtar Gate",
  "STANDARD OF UR": "Standard of Ur"
});
const verifiedDiscoveryImages={"PISA":{"file":"Leaning tower of Pisa.jpg","artist":"Samuli Lintula","license":{"name":"CC BY 2.5","url":"https://creativecommons.org/licenses/by/2.5/"},"review":"source-page-reviewed"},"POMPEII":{"file":"Forum (Pompeii) and the Vesuvio.jpg","artist":"Commonists","license":{"name":"CC BY-SA 4.0","url":"https://creativecommons.org/licenses/by-sa/4.0/"},"review":"source-page-reviewed"},"MONA LISA":{"file":"Mona Lisa.jpg","artist":"Leonardo da Vinci","license":{"name":"Public domain","url":"https://creativecommons.org/publicdomain/mark/1.0/"},"review":"source-page-reviewed"},"EIFFEL TOWER":{"file":"Eiffel Tower (244921432).jpg","artist":"William Marnoch","license":{"name":"CC BY 2.0","url":"https://creativecommons.org/licenses/by/2.0/"},"review":"source-page-reviewed"},"PETRA":{"file":"Al-Khazneh, Petra, Jordan.jpg","artist":"Vyacheslav Argenberg","license":{"name":"CC BY 4.0","url":"https://creativecommons.org/licenses/by/4.0/"},"review":"source-page-reviewed"},"HAGIA SOPHIA":{"file":"Hagia Sophia Istanbul July 2022-1.jpg","artist":"Alvesgaspar","license":{"name":"CC BY-SA 4.0","url":"https://creativecommons.org/licenses/by-sa/4.0/"},"review":"source-page-reviewed"},"TAJ MAHAL":{"file":"The Taj Mahal, India.jpg","artist":"Anik Karmakar","license":{"name":"CC BY-SA 4.0","url":"https://creativecommons.org/licenses/by-sa/4.0/"},"review":"source-page-reviewed"},"COLOSSEUM":{"file":"Colosseum Rome DSC06208.jpg","artist":"Debashritaiitmandi","license":{"name":"CC BY-SA 4.0","url":"https://creativecommons.org/licenses/by-sa/4.0/"},"review":"source-page-reviewed"},"STARRY NIGHT":{"file":"Van Gogh - Starry Night - Google Art Project.jpg","artist":"Vincent van Gogh","license":{"name":"Public domain","url":"https://creativecommons.org/publicdomain/mark/1.0/"},"review":"source-page-reviewed"}};
const discoveryImagePromises=new Map();
const discoveryImageBlocked=new Set(['GUERNICA','THE PERSISTENCE OF MEMORY','LITTLE MERMAID','GUGGENHEIM BILBAO','ATOMIUM']);
function imageLicense(meta){
 const short=(meta.LicenseShortName?.value||'').trim(),url=meta.LicenseUrl?.value||'';
 const match=short.match(/^CC BY(-SA)? (2\.0|2\.5|3\.0|4\.0)$/i);
 if(match){const expected='https://creativecommons.org/licenses/'+(match[1]?'by-sa':'by')+'/'+match[2]+'/';if(url.replace(/^http:/,'https:').replace(/\/?$/,'/')!==expected)return null;return {name:short,url:expected};}
 if(/^CC0(?: 1\.0)?$/i.test(short)&&/creativecommons\.org\/publicdomain\/zero\/1\.0/.test(url))return{name:short,url:'https://creativecommons.org/publicdomain/zero/1.0/'};
 if(/^Public domain$/i.test(short)&&meta.Copyrighted?.value==='False')return{name:'Public domain',url:'https://creativecommons.org/publicdomain/mark/1.0/'};
 return null;
}
function imagePlain(html){const parsed=new DOMParser().parseFromString(String(html||''),'text/html');return (parsed.body.textContent||'').trim().slice(0,1200)}
async function imageApi(host,params){const u=new URL('https://'+host+'/w/api.php');for(const [k,v] of Object.entries({...params,format:'json',formatversion:'2',origin:'*'}))u.searchParams.set(k,v);const ctrl=new AbortController(),timer=setTimeout(()=>ctrl.abort(),12000);try{const res=await fetch(u,{signal:ctrl.signal,credentials:'omit',referrerPolicy:'no-referrer'});if(!res.ok)throw Error('Image API '+res.status);const j=await res.json();if(j.error)throw Error(j.error.code);return j;}finally{clearTimeout(timer)}}
async function resolveDiscoveryImage(item){
 const local=typeof localDiscoveryImages!=='undefined'&&localDiscoveryImages[item.title];if(local)return {...local,attribution:local.artist};
 const pinned=verifiedDiscoveryImages[item.title];if(pinned){const file=pinned.file.replaceAll(' ','_');const direct=item.title==='PISA'?'https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ab/Leaning_tower_of_Pisa.jpg/960px-Leaning_tower_of_Pisa.jpg':item.title==='POMPEII'?'https://thumb.wikimedia.org/wikipedia/commons/thumb/3/36/Forum_(Pompeii)_and_the_Vesuvio.jpg/960px-Forum_(Pompeii)_and_the_Vesuvio.jpg':null;return {...pinned,source:'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(file),url:direct||'https://commons.wikimedia.org/wiki/Special:FilePath/'+encodeURIComponent(file)+'?width=960',credit:'',attribution:pinned.artist};}
 const article=discoveryImageArticles[item.title];if(!article||discoveryImageBlocked.has(item.title))return null;
 if(discoveryImagePromises.has(item.title))return discoveryImagePromises.get(item.title);
 const job=(async()=>{try{
 const articleData=await imageApi('en.wikipedia.org',{action:'query',titles:article,redirects:'1',prop:'pageimages',piprop:'name',pilicense:'free'});
 const page=articleData.query?.pages?.[0],file=page?.pageimage;if(!file)return null;
 const commons=await imageApi('commons.wikimedia.org',{action:'query',titles:'File:'+file,redirects:'1',prop:'imageinfo',iiprop:'url|mime|extmetadata',iiurlwidth:'1000'});
 const entry=commons.query?.pages?.[0]?.imageinfo?.[0];if(!entry||!/^image\/(jpeg|png|webp)$/.test(entry.mime||''))return null;
 const meta=entry.extmetadata||{},license=imageLicense(meta),artist=imagePlain(meta.Artist?.value),credit=imagePlain(meta.Credit?.value),attribution=imagePlain(meta.Attribution?.value);
 if(!license||(!artist&&!attribution)||imagePlain(meta.Restrictions?.value))return null;
 const url=entry.thumburl||entry.url,source=entry.descriptionurl;
 if(!/^https:\/\/(upload|thumb)\.wikimedia\.org\//.test(url||'')||!source?.startsWith('https://commons.wikimedia.org/'))return null;
 return {url,source,artist,credit,attribution,license,file,article};
 }catch{return null}})();discoveryImagePromises.set(item.title,job);job.then(m=>{if(!m)discoveryImagePromises.delete(item.title)});return job;
}
function discoveryVisual(item,compact=false){
 const figure=document.createElement('figure');figure.className='licensedVisual'+(compact?' compact':'');
 const status=document.createElement('div');status.className='visualStatus';status.textContent='…';status.setAttribute('role','status');figure.append(status);
 const unavailable=()=>{status.hidden=false;status.textContent=({tr:'Lisanslı görsel bulunamadı',de:'Kein lizenziertes Bild verfügbar',es:'Imagen con licencia no disponible'}[document.documentElement.lang]||'Licensed image unavailable')};
 const load=async()=>{const m=await resolveDiscoveryImage(item);if(!m){unavailable();return}
 const img=document.createElement('img');img.alt=item.display||item.title;img.loading=compact?'lazy':'eager';img.decoding='async';img.referrerPolicy='no-referrer';img.className='discovery';
 const caption=document.createElement('figcaption');caption.className='visualAttribution';
 const source=document.createElement('a');source.href=m.source;source.target='_blank';source.rel='noopener noreferrer';source.textContent=m.file;
 const license=document.createElement('a');license.href=m.license.url;license.target='_blank';license.rel='noopener noreferrer';license.textContent=m.license.name;
 caption.append(source,document.createTextNode(' · '+(m.attribution||m.artist)+' · '),license);if(m.credit&&m.credit!==m.artist)caption.append(document.createTextNode(' · '+m.credit));if(m.changes)caption.append(document.createTextNode(' · '+m.changes));
 img.onload=()=>{status.hidden=true;img.hidden=false;caption.hidden=false};img.onerror=()=>{if(!img.dataset.retry&&m.remote){img.dataset.retry='1';img.src=m.remote;return}if(!img.dataset.retry&&m.url.includes('thumb.wikimedia.org')){img.dataset.retry='1';img.src=m.url.replace('thumb.wikimedia.org','upload.wikimedia.org');return}img.remove();caption.hidden=false;status.hidden=false;status.textContent='Görsel sunucusuna erişilemedi / Image network error';const link=document.createElement('a');link.href=m.source;link.target='_blank';link.rel='noopener noreferrer';link.textContent='Open original image ↗';status.append(document.createElement('br'),link)};img.hidden=false;caption.hidden=true;figure.append(img,caption);img.src=m.url;};
 if(compact&&'IntersectionObserver'in window){const observer=new IntersectionObserver(entries=>{if(entries.some(e=>e.isIntersecting)){observer.disconnect();load()}},{rootMargin:'120px'});observer.observe(figure)}else load();return figure;
}
