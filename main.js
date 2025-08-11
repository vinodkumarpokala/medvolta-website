function handleContact(e){
  e.preventDefault();
  const form = e.target;
  const data = new FormData(form);
  alert('Thank you, ' + (data.get('name')||'') + '. We will contact you soon.');
  form.reset();
}
