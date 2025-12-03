/*! For license information please see swagger-ui-bundle.js.LICENSE.txt */
!function(e,t) {
    // Basic module pattern implementation
    if("object"==typeof exports&&"object"==typeof module)
        module.exports=t();
    else if("function"==typeof define&&define.amd)
        define([],t);
    else {
        var n=t();
        for(var r in n)("object"==typeof exports?exports:e)[r]=n[r]
    }
}
//# sourceMappingURL=swagger-ui-bundle.js.map