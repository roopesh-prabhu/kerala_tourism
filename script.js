document.addEventListener('DOMContentLoaded', () => {
  const tabs = {
    home: document.getElementById('home-tab'),
    destinations: document.getElementById('destinations-tab'),
    contact: document.getElementById('contact-tab'),
    summary: document.getElementById('summary-tab'),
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
  const summaryContent = document.getElementById('summaryContent');

  // Date and Duration Auto-Calculation
  const durationInput = document.getElementById('durationDays');
  const startDateInput = document.getElementById('startDate');
  const endDateInput = document.getElementById('endDate');

  function calculateEndDate() {
    const startDate = startDateInput.value;
    const duration = parseInt(durationInput.value) || 0;

    if (startDate && duration > 0) {
      const start = new Date(startDate);
      const end = new Date(start);
      end.setDate(end.getDate() + duration - 1); // -1 because start day is day 1
      const endDateString = end.toISOString().split('T')[0];
      endDateInput.value = endDateString;
    }
  }

  function calculateDuration() {
    const startDate = startDateInput.value;
    const endDate = endDateInput.value;

    if (startDate && endDate) {
      const start = new Date(startDate);
      const end = new Date(endDate);
      
      if (end >= start) {
        const timeDiff = end - start;
        const daysDiff = Math.ceil(timeDiff / (1000 * 60 * 60 * 24)) + 1; // +1 to include start day
        durationInput.value = daysDiff;
      }
    }
  }

  durationInput.addEventListener('change', calculateEndDate);
  startDateInput.addEventListener('change', calculateEndDate);
  endDateInput.addEventListener('change', calculateDuration);

  // Validate maximum duration
  durationInput.addEventListener('input', () => {
    const duration = parseInt(durationInput.value) || 0;
    if (duration > 10) {
      alert('Maximum duration of trip is 10 days');
      durationInput.value = 10;
      calculateEndDate();
    }
  });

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

  const guideRadios = document.querySelectorAll('input[name="guideRequired"]');
  const guideOptions = document.getElementById('guideOptions');
  const guideSpecialist = document.getElementById('guideSpecialist');

  function toggleGuideOptions() {
    const selected = document.querySelector('input[name="guideRequired"]:checked')?.value;
    if (selected === 'yes') {
      guideOptions.classList.remove('hidden');
      guideSpecialist.required = true;
    } else {
      guideOptions.classList.add('hidden');
      guideSpecialist.required = false;
      guideSpecialist.value = '';
    }
  }

  guideRadios.forEach(radio => radio.addEventListener('change', toggleGuideOptions));
  toggleGuideOptions();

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

  form.addEventListener('submit', async event => {
    event.preventDefault();

    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }

    const fullName = form.fullName.value.trim();
    const bookingData = {
      fullName,
      phone: form.phone.value.trim(),
      email: form.email.value.trim(),
      destination: form.destination.value,
      durationDays: form.durationDays.value,
      startDate: form.startDate.value,
      endDate: form.endDate.value,
      guideRequired: document.querySelector('input[name="guideRequired"]:checked').value,
      guideSpecialist: form.guideSpecialist.value || 'None selected',
    };

    const travelers = Array.from(travelerList.querySelectorAll('.traveler-block')).map((block, index) => ({
      name: block.querySelector('input[name="travelerName[]"]').value.trim(),
      food: block.querySelector('select[name="foodPreference[]"]').value,
      stay: block.querySelector('select[name="stayPreference[]"]').value,
    }));

    try {
      // Send booking data to backend
      const response = await fetch('/submit_booking', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(bookingData),
      });

      const result = await response.json();

      if (!response.ok) {
        alert(`Error: ${result.error || 'Failed to submit booking'}`);
        return;
      }

      // Display summary after successful database save
      summaryContent.innerHTML = `
        <div class="booking-summary">
          <h3>Thank you, ${bookingData.fullName}!</h3>
          <p><strong style="color: green;">✓ Your booking has been saved to our database!</strong></p>
          <p>Booking ID: <strong>${result.bookingId}</strong></p>
          <p>Your booking details are below:</p>
          <dl>
            <dt>Phone</dt><dd>${bookingData.phone}</dd>
            <dt>Email</dt><dd>${bookingData.email}</dd>
            <dt>Destination</dt><dd>${bookingData.destination}</dd>
            <dt>Trip Duration</dt><dd>${bookingData.durationDays} days</dd>
            <dt>Start Date</dt><dd>${bookingData.startDate}</dd>
            <dt>End Date</dt><dd>${bookingData.endDate}</dd>
            <dt>Guide Required</dt><dd>${bookingData.guideRequired === 'yes' ? 'Yes' : 'No'}</dd>
            ${bookingData.guideRequired === 'yes' ? `<dt>Guide Specialist</dt><dd>${bookingData.guideSpecialist}</dd>` : ''}
          </dl>
          <div class="traveler-summary">
            <h4>Travelers</h4>
            ${travelers.map((traveler, idx) => `
              <div class="traveler-summary-item">
                <strong>Traveler ${idx + 1}</strong>
                <p>Name: ${traveler.name}</p>
                <p>Food: ${traveler.food}</p>
                <p>Stay: ${traveler.stay}</p>
              </div>
            `).join('')}
          </div>
        </div>
      `;

      showTab('summary');
      form.reset();
      toggleGuideOptions();
      travelerList.innerHTML = '';
      travelerList.appendChild(createTravelerBlock());
      updateTravelerTitles();
    } catch (error) {
      console.error('Error submitting booking:', error);
      alert('Error: Could not submit booking. Please try again.');
    }
  });

  updateTravelerTitles();
});
