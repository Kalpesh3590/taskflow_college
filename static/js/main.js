setTimeout(()=>document.querySelectorAll('.alert').forEach(el=>bootstrap.Alert.getOrCreateInstance(el).close()),4000);
const themeToggle=document.getElementById('themeToggle');
if(localStorage.getItem('taskflow-theme')==='dark') document.body.classList.add('dark');
function syncThemeIcon(){if(themeToggle)themeToggle.innerHTML=document.body.classList.contains('dark')?'<i class="bi bi-sun"></i>':'<i class="bi bi-moon-stars"></i>';}
syncThemeIcon();
themeToggle?.addEventListener('click',()=>{document.body.classList.toggle('dark');localStorage.setItem('taskflow-theme',document.body.classList.contains('dark')?'dark':'light');syncThemeIcon();});
