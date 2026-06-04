document.addEventListener('DOMContentLoaded', () => {
  // Pricing data - rates per person per day
  const pricingData = {
    'Munnar Hills': 4999,
    'Alleppey Houseboats': 1500,
    'Wayanad Wildlife': 5999,
    'Vadakkunatha Temple': 1999,
    'Anamudi Hills': 6999,
    'Gavi Visit': 7499,
    'Thrissur Kalamandalam': 2499,
  };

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

  // Pricing elements
  const destinationSelect = document.getElementById('commonDestination');
  const numberOfTravelersInput = document.getElementById('numberOfTravelers');
  const pricePerDayDisplay = document.getElementById('pricePerDay');
  const totalPriceDisplay = document.getElementById('totalPrice');
  const pricingSummary = document.getElementById('pricingSummary');
  const summaryPricePerDay = document.getElementById('summaryPricePerDay');
  const summaryTravelers = document.getElementById('summaryTravelers');
  const summaryDuration = document.getElementById('summaryDuration');

  // Date and Duration
  const durationInput = document.getElementById('durationDays');
  const startDateInput = document.getElementById('startDate');

  function updatePricing() {
    const destination = destinationSelect.value;
    const travelers = parseInt(numberOfTravelersInput.value) || 1;
    const duration = parseInt(durationInput.value) || 1;

    if (!destination) {
      pricePerDayDisplay.textContent = '—';
      totalPriceDisplay.textContent = '0';
      return;
    }

    const pricePerPerson = pricingData[destination];
    if (!pricePerPerson) return;

    // Display price per person per day
    pricePerDayDisplay.textContent = pricePerPerson.toLocaleString('en-IN');

    // Calculate total: (Number of Travelers) * (Base Rate) * (Duration in Days)
    const totalPrice = travelers * pricePerPerson * duration;

    // Update summary displays
    summaryPricePerDay.textContent = pricePerPerson.toLocaleString('en-IN');
    summaryTravelers.textContent = travelers;
    summaryDuration.textContent = duration;
    totalPriceDisplay.textContent = totalPrice.toLocaleString('en-IN');
  }

  durationInput.addEventListener('change', updatePricing);
  startDateInput.addEventListener('change', updatePricing);
  destinationSelect.addEventListener('change', updatePricing);
  numberOfTravelersInput.addEventListener('input', updatePricing);

  // duration is now a select with fixed options; updatePricing will handle totals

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
          <label>Age</label>
          <input type="number" name="travelerAge[]" min="0" value="30" required>
        </div>
      </div>
    `;

    return block;
  }

  addTravelerBtn.addEventListener('click', () => {
    // increment numberOfTravelers and sync blocks
    const current = parseInt(numberOfTravelersInput.value) || 1;
    numberOfTravelersInput.value = current + 1;
    syncTravelerBlocksToNumber(parseInt(numberOfTravelersInput.value));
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
      // decrement number input
      const current = Math.max(1, parseInt(numberOfTravelersInput.value) || 1);
      numberOfTravelersInput.value = Math.max(1, current - 1);
      updateTravelerTitles();
    }
  });

  // Ensure traveler blocks match the numeric input
  function syncTravelerBlocksToNumber(n) {
    n = Math.max(1, parseInt(n) || 1);
    const current = travelerList.querySelectorAll('.traveler-block').length;
    if (current < n) {
      for (let i = current; i < n; i++) {
        travelerList.appendChild(createTravelerBlock());
      }
    } else if (current > n) {
      for (let i = current; i > n; i--) {
        const last = travelerList.querySelector('.traveler-block:last-child');
        if (last) last.remove();
      }
    }
    updateTravelerTitles();
  }

  // Listen to changes on number of travelers input
  numberOfTravelersInput.addEventListener('input', () => {
    let val = parseInt(numberOfTravelersInput.value) || 1;
    if (val < 1) val = 1;
    if (val > 50) val = 50;
    numberOfTravelersInput.value = val;
    syncTravelerBlocksToNumber(val);
    updatePricing();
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

    const destination = form.destination.value;
    const travelers = parseInt(numberOfTravelersInput.value) || 1;
    const duration = parseInt(durationInput.value) || 1;
    const pricePerPerson = pricingData[destination];
    const totalAmount = travelers * pricePerPerson * duration;

    const fullName = form.fullName.value.trim();
    const bookingData = {
      fullName,
      phone: form.phone.value.trim(),
      email: form.email.value.trim(),
      destination,
      numberOfTravelers: travelers,
      durationDays: duration,
      startDate: form.startDate.value,
      pricePerPerson,
      totalAmount,
      guideRequired: document.querySelector('input[name="guideRequired"]:checked').value,
      guideSpecialist: form.guideSpecialist.value || 'None selected',
    };

    const travelers_list = Array.from(travelerList.querySelectorAll('.traveler-block')).map((block, index) => ({
      name: block.querySelector('input[name="travelerName[]"]').value.trim(),
      food: block.querySelector('select[name="foodPreference[]"]').value,
      age: parseInt(block.querySelector('input[name="travelerAge[]"]')?.value) || null,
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

      // Display summary with receipt link
      summaryContent.innerHTML = `
        <div class="booking-summary">
          <h3>Thank you, ${bookingData.fullName}!</h3>
          <p><strong style="color: green;">✓ Your booking has been saved successfully!</strong></p>
          <p>Booking ID: <strong>${result.bookingId}</strong></p>
          <p>Transaction ID: <strong>${result.transactionId}</strong></p>
          <p><a href="${result.receiptUrl}" target="_blank" class="btn btn-primary" style="display: inline-block; margin: 15px 0;">Bill</a></p>
          <p>Your booking details are below:</p>
          <dl>
            <dt>Phone</dt><dd>${bookingData.phone}</dd>
            <dt>Email</dt><dd>${bookingData.email}</dd>
            <dt>Destination</dt><dd>${bookingData.destination}</dd>
            <dt>Number of Travelers</dt><dd>${bookingData.numberOfTravelers}</dd>
            <dt>Trip Duration</dt><dd>${bookingData.durationDays} days</dd>
            <dt>Start Date</dt><dd>${bookingData.startDate}</dd>
            <dt>Price per Person (per day)</dt><dd>₹${bookingData.pricePerPerson.toLocaleString('en-IN')}</dd>
            <dt>Total Amount</dt><dd style="color: #1abc9c; font-weight: bold;">₹${bookingData.totalAmount.toLocaleString('en-IN')}</dd>
            <dt>Guide Required</dt><dd>${bookingData.guideRequired === 'yes' ? 'Yes' : 'No'}</dd>
            ${bookingData.guideRequired === 'yes' ? `<dt>Guide Specialist</dt><dd>${bookingData.guideSpecialist}</dd>` : ''}
          </dl>
          <div class="traveler-summary">
            <h4>Travelers</h4>
            ${travelers_list.map((traveler, idx) => `
              <div class="traveler-summary-item">
                <strong>Traveler ${idx + 1}</strong>
                <p>Name: ${traveler.name}</p>
                <p>Food: ${traveler.food}</p>
                <p>Age: ${traveler.age ?? '—'}</p>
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
      updatePricing();
    } catch (error) {
      console.error('Error submitting booking:', error);
      alert('Error: Could not submit booking. Please try again.');
    }
  });

  updateTravelerTitles();
  // Ensure number input matches current blocks on load
  numberOfTravelersInput.value = travelerList.querySelectorAll('.traveler-block').length;
  syncTravelerBlocksToNumber(numberOfTravelersInput.value);
  updatePricing();
});
