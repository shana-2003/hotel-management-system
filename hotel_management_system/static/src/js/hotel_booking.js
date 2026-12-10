/** @odoo-module **/
import publicWidget from "@web/legacy/js/public/public_widget";
/**
 * Custom selection widget for the Odoo website portal.
 * This widget provides an accessible and styled dropdown menu
 * to replace the default HTML select element.
 */
publicWidget.registry.PortalCustomSelection = publicWidget.Widget.extend({
    selector: '.booking-form',
    events: {
        'click .submit-button': '_onToggleDropdown',
        'keydown .submit-button': '_onButtonKeydown',

    },
    /**
     * Initializes the widget and sets up event listeners.
     * @override
     */
    start() {
        this.$button = this.$el.find('.submit-button');
        // this.$dropdownArea = this.$el.find('.dropdown-area');
        // this.$dropdown = this.$el.find('.select-dropdown');
        // this.$options = this.$el.find('.select-dropdown li');
        // this.$selectedValue = this.$el.find('.selected-value');
        // Bind the document click event handler to the widget instance
        this._onDocumentClick = this._onDocumentClick.bind(this);
        document.addEventListener('click', this._onDocumentClick);
        return this._super(...arguments);
    },
    /**
     * Cleans up the event listeners when the widget is destroyed.
     * @override
     */
    destroy() {
        document.removeEventListener('click', this._onDocumentClick);
        this._super(...arguments);
    },
    /**
     * Closes the dropdown if the user clicks outside of the widget.
     * @param {Event} ev
     */
    _onDocumentClick(ev) {
        if (!this.el.contains(ev.target)) {
            this._toggleDropdown(false);
        }
    },
    /**
     * Toggles the dropdown visibility on button click.
     * @param {Event} ev
     */
    _onToggleDropdown(ev) {
        ev.preventDefault();
        const isOpen = this.$dropdownArea.hasClass('hidden');
        this._toggleDropdown(isOpen);
    },
    /**
     * Handles keyboard navigation on the button.
     * @param {Event} ev
     */
    _onButtonKeydown(ev) {
        if (ev.key === 'Enter' || ev.key === ' ') {
            ev.preventDefault();
            this._onToggleDropdown(ev);
        }
    },
    /**
     * Handles keyboard navigation and selection within the dropdown options.
     * @param {Event} ev
     */
    _onOptionKeydown(ev) {
        const $current = $(ev.currentTarget);
        const index = this.$options.index($current);
        if (ev.key === 'Enter' || ev.key === ' ') {
            ev.preventDefault();
            this._selectOption($current);
        } else if (ev.key === 'ArrowDown') {
            ev.preventDefault();
            const $next = this.$options.eq((index + 1) % this.$options.length);
            $next.focus();
        } else if (ev.key === 'ArrowUp') {
            ev.preventDefault();
            const $prev = this.$options.eq((index - 1 + this.$options.length) % this.$options.length);
            $prev.focus();
        } else if (ev.key === 'Escape') {
            ev.preventDefault();
            this._toggleDropdown(false);
            this.$button.focus();
        }
    },
    /**
     * Handles option selection on click.
     * @param {Event} ev
     */
    _onSelectOption(ev) {
        const $option = $(ev.currentTarget);
        this._selectOption($option);
    },
    /**
     * Shows or hides the dropdown and updates accessibility attributes.
     * @param {boolean} show
     */
    _toggleDropdown(show) {
        this.$dropdownArea.toggleClass('hidden', !show);
        this.$button.attr('aria-expanded', show);
        this.$el.toggleClass('border-primary', show);
        if (show) {
            this.$options.first().focus();
        }
    },
    /**
     * Selects an option, updates the hidden input, and closes the dropdown.
     * @param {jQuery} $option
     */
    _selectOption($option) {
        const value = $option.data('value');
        const label = $option.text().replace(/\s*<i.*?>.*?<\/i>\s*/g, '');

        this.$options.find('.fa-check').remove();
        $option.prepend('<i class="fa-solid fa-check me-1"></i>');
        this.$options.removeClass('selected').attr('aria-selected', 'false');
        $option.addClass('selected').attr('aria-selected', 'true');

        this.$selectedValue.text(label);
        const $input = this.$('.dropdown-value-input');
        $input.val(value).trigger('change');
        this._toggleDropdown(false);
        this.$button.focus();
    },
});
