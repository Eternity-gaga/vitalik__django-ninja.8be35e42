/*! For license information please see swagger-ui-bundle.js.LICENSE.txt */
!function(e,t) {
    "use strict";
    function n(e,t) {
        for(var n=0;n<t.length;n++) {
            var r=t[n];
            r.enumerable=r.enumerable||!1,
            r.configurable=!0,
            "value"in r&&(r.writable=!0),
            Object.defineProperty(e,r.key,r)
        }
    }
    function r(e,t,r) {
        return t&&n(e.prototype,t),
        r&&n(e,r),
        e
    }
    function o() {
        return o=Object.assign||function(e) {
            for(var t=1;t<arguments.length;t++) {
                var n=arguments[t];
                for(var r in n)
                    Object.prototype.hasOwnProperty.call(n,r)&&(e[r]=n[r])
            }
            return e
        },
        o.apply(this,arguments)
    }
    "object"==typeof exports&&"object"==typeof module?module.exports=t():"function"==typeof define&&define.amd?define([],t):"object"==typeof exports?exports.swaggerUiBundle=t():e.swaggerUiBundle=t()
}
//# sourceMappingURL=swagger-ui-bundle.js.map