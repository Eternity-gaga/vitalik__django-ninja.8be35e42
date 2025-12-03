/*! For license information please see swagger-ui-bundle.js.LICENSE.txt */
!function(e,t) {
    // Basic module export pattern
    if(typeof exports==='object'&&typeof module!=='undefined') {
        // CommonJS/Node environment
        module.exports = t();
    } else if(typeof define==='function'&&define.amd) {
        // AMD/RequireJS environment
        define([], t);
    } else {
        // Browser global environment
        e.swaggerUiBundle = t();
    }
}
//# sourceMappingURL=swagger-ui-bundle.js.map