// Mock map: shows coordinates as text. The real component renders a Google Map (see lib/googleMaps.js).
export default function ClaimMap({ lat, lng }) {
  return <div data-component="ClaimMap">Map placeholder: {lat}, {lng}</div>;
}
