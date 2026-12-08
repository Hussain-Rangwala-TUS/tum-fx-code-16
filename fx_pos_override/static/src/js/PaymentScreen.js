odoo.define('fx_pos_override.PaymentScreen', function (require) {
    'use strict';
    const PaymentScreen = require('point_of_sale.PaymentScreen');
    const Registries = require('point_of_sale.Registries');
    const FxPaymentScreen = (Screen) => class extends Screen {};
    Registries.Component.extend(PaymentScreen, FxPaymentScreen);
    return FxPaymentScreen;
});
