// ==UserScript==
// @name         ScratchWeb
// @namespace    http://github.com/ScratchWeb-net/ScratchWeb
// @version      2
// @description  Client-side user script for ScratchWeb
// @author       Luke-Software1024
// @match        https://scratch.mit.edu/*
// @run-at       document-start
// @license      GPL-3.0
// @downloadURL https://update.greasyfork.org/scripts/612641/ScratchWeb.user.js
// @updateURL https://update.greasyfork.org/scripts/612641/ScratchWeb.meta.js
// ==/UserScript==
 
(function() {
    'use strict';
 
    const f = unsafeWindow.fetch;
    unsafeWindow.fetch = async function (req, opt) {
        if (typeof req.url === "string") {
            if (req.url.startsWith("https://translate-service.scratch.mit.edu")) {
                const usp = new URLSearchParams(req.url.split("?")[1]);
                const lang = usp.get("language");
                const text = usp.get("text");
                return f(`http://localhost/translate?language=${lang}&text=${text}`, opt);
            } else if (req.url.startsWith("https://synthesis-service.scratch.mit.edu")) {
                const usp = new URLSearchParams(req.url.split("?")[1]);
                const gender = usp.get("gender");
                const text = usp.get("text");
                return f(`http://localhost/synth?gender=${gender}&text=${text}`, opt);
            }
        }
        return f(req, opt);
    }
})();
