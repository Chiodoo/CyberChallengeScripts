function sleep (time) {
	return new Promise((resolve) => setTimeout(resolve, time));
}

window.onload = function() {
	$("main").fadeIn("slow", function() {
		var pages = ["home", "demo", "features", "about", "device"];
		pages.forEach(function(page) {
			$("#" + page).click(function() {
    			$("main").fadeOut(function() {
        			location = "/" + page;
    	  		});
    		});    
		});

		// check if an element with distance id is found in the page
		if( $("#distance").length > 0 ) {
			sleep(2000).then(() => {
				navigator.geolocation.getCurrentPosition(function(position) {
				    $.ajax("/api/auth", {
				        data: JSON.stringify({
				          latitude: position.coords.latitude, 
				          longitude: position.coords.longitude
				        }),
				        contentType: 'application/json',
				        type: 'POST',
				        success: function(result) {
				        	var message = 'You are too far away';
				        	if(result.access) {
				        		message = 'You are in the headquarter';
 				        		$("#device").text("Access Granted");
				        		$("#device").addClass("btn-success");
				        	} else {
				        		if(result.distance < 8000) {
				        			message = 'You are ' + result.distance + ' km far away';
				        		}
				        		$("#device").addClass("btn-danger");
				        	}
				        	$("#distance").text(message);
				        	$("#device").fadeIn("slow");
				        },
				        error: function(error) {
				        	$("#device").text('Error ' + error.message + ' occurred while acquiring position');
				            // error.code can be:
				            //   0: unknown error
				            //   1: permission denied
				            //   2: position unavailable (error response from locaton provider)
				            //   3: timed out
				        }
				    });
			  	});
			});
		};
  	});
};