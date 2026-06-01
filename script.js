document.addEventListener('DOMContentLoaded', () => {
  const tabs = {
    home: document.getElementById('home-tab'),
    destinations: document.getElementById('destinations-tab'),
    contact: document.getElementById('contact-tab'),
  };

  const exploreBtn = document.getElementById('exploreTabBtn');
  const bookBtn = document.getElementById('bookTabBtn');
  const backButtons = document.querySelectorAll('.back-btn');
  const navLinks = document.querySelectorAll('.site-nav a');
  const navToggle = document.querySelector('.nav-toggle');
  const siteNav = document.querySelector('.site-nav');
  const form = document.getElementById('bookingForm');
  const addTravelerBtn = document.getElementById('addTravelerBtn');
  const travelerList = document.getElementById('travelerList');

  function showTab(tabName) {
    Object.values(tabs).forEach(tab => tab.classList.add('hidden'));
    const selectedTab = tabs[tabName];
    if (selectedTab) {
      selectedTab.classList.remove('hidden');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  }

  function updateTravelerTitles() {
    travelerList.querySelectorAll('.traveler-block').forEach((block, index) => {
      const title = block.querySelector('.traveler-title h4');
      title.textContent = `Traveler ${index + 1}`;
      const removeBtn = block.querySelector('.remove-traveler');
      removeBtn.disabled = travelerList.children.length === 1;
    });
  }

  function createTravelerBlock() {
    const block = document.createElement('div');
    block.className = 'traveler-block';
    block.innerHTML = `
      <div class="traveler-title">
        <h4>Traveler</h4>
        <button type="button" class="btn btn-tertiary remove-traveler">Remove</button>
      </div>
      <div class="form-grid">
        <div class="form-group">
          <label>Traveler Name</label>
          <input type="text" name="travelerName[]" placeholder="Traveler name" required>
        </div>
        <div class="form-group">
          <label>Food Preference</label>
          <select name="foodPreference[]" required>
            <option value="" disabled selected>Select food preference</option>
            <option value="Vegetarian">Vegetarian</option>
            <option value="Non-Vegetarian">Non-Vegetarian</option>
            <option value="Vegan">Vegan</option>
            <option value="Mixed">Mixed</option>
          </select>
        </div>
        <div class="form-group">
          <label>Stay Preference</label>
          <select name="stayPreference[]" required>
            <option value="" disabled selected>Select stay style</option>
            <option value="Premium">Premium</option>
            <option value="Middle Class">Middle Class</option>
            <option value="Dormitory">Dormitory</option>
          </select>
        </div>
      </div>
    `;

    return block;
  }

  addTravelerBtn.addEventListener('click', () => {
    travelerList.appendChild(createTravelerBlock());
    updateTravelerTitles();
  });

  travelerList.addEventListener('click', event => {
    const removeButton = event.target.closest('.remove-traveler');
    if (!removeButton) return;
    const travelerBlock = removeButton.closest('.traveler-block');
    if (travelerList.children.length > 1 && travelerBlock) {
      travelerBlock.remove();
      updateTravelerTitles();
    }
  });

  exploreBtn.addEventListener('click', () => showTab('destinations'));
  bookBtn.addEventListener('click', () => showTab('contact'));

  backButtons.forEach(button => {
    button.addEventListener('click', () => showTab(button.dataset.target));
  });

  navLinks.forEach(link => {
    link.addEventListener('click', event => {
      event.preventDefault();
      const targetId = link.getAttribute('href').replace('#', '');
      if (tabs[targetId]) {
        showTab(targetId);
      }
      if (window.innerWidth <= 720 && siteNav.classList.contains('active')) {
        siteNav.classList.remove('active');
      }
    });
  });

  navToggle.addEventListener('click', () => {
    siteNav.classList.toggle('active');
  });

  form.addEventListener('submit', event => {
    event.preventDefault();

    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }

    const fullName = form.fullName.value.trim();
    alert(`Thank you, ${fullName}! Our team will contact you shortly.`);
    form.reset();
    travelerList.innerHTML = '';
    travelerList.appendChild(createTravelerBlock());
    updateTravelerTitles();
  });

  updateTravelerTitles();
});
